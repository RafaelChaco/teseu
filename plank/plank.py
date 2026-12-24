"""As ferramentas do Plank. O README.md explica como usar.

    salvar(agente, "robo.json", vida=1)     # tudo o que faz este agente ser quem é, em um JSON
    estado = ler("robo.json")
    novo = trocar(estado, "decisao")        # a parte nova entra com memória e diário em branco
    agente = carregar(novo, Robo())         # põe as lembranças em um agente recém-criado
    comparar(turnos_de_um, turnos_do_outro, ["porta"])  # a primeira decisão diferente

O agente é seu, e pode ser de qualquer classe. Ele só precisa ter três dicionários, com um item
para cada parte: `instrucoes` (texto), `memorias` (texto) e `diarios` (lista).

O Plank supõe que uma parte é só as instruções dela mais o que ela lembra. Trocar uma parte é, na
prática, apagar as lembranças dela.
"""

import copy
import json
from pathlib import Path

DO_PLANK = ("vidas_vividas", "trocas", "instrucoes", "memorias", "diarios")
TIPOS = {"instrucoes": str, "memorias": str, "diarios": list}


def conferir(agente) -> None:
    """Para com um aviso claro se o agente não tem o que o Plank precisa."""
    for nome, tipo in TIPOS.items():
        valor = getattr(agente, nome, None)
        if not isinstance(valor, dict) or not valor:
            raise ValueError(f"o agente precisa ter `{nome}`: um dicionário com as partes")
        for parte, item in valor.items():
            if not isinstance(parte, str) or not isinstance(item, tipo):
                raise ValueError(f"`{nome}`, parte {parte!r}: o nome precisa ser texto (str) e o "
                                 f"valor precisa ser {tipo.__name__}")
        if set(valor) != set(agente.instrucoes):
            raise ValueError(f"`{nome}` e `instrucoes` não têm as mesmas partes")


def salvar(agente, arquivo, vida: int, trocas=(), extras: dict | None = None) -> dict:
    """Escreve o agente inteiro. `vida` é a última que ele viveu. Nunca apaga um salvo antigo.

    `trocas` é a lista que veio em `estado["trocas"]`: o agente não a conhece. `extras` guarda o
    que mais você quiser anotar, como o modelo de IA.
    """
    conferir(agente)
    extras = extras or {}
    if repetidos := set(extras) & set(DO_PLANK):
        raise ValueError(f"estes nomes já são do Plank: {sorted(repetidos)}")
    estado = {"vidas_vividas": vida, **extras, "trocas": list(trocas),
              "instrucoes": agente.instrucoes, "memorias": agente.memorias,
              "diarios": agente.diarios}
    texto = json.dumps(estado, ensure_ascii=False, indent=2)  # antes de criar o arquivo
    arquivo = Path(arquivo)
    arquivo.parent.mkdir(parents=True, exist_ok=True)
    with open(arquivo, "x", encoding="utf-8") as f:  # "x": dá erro se o arquivo já existir
        f.write(texto + "\n")
    return json.loads(texto)


def ler(arquivo) -> dict:
    return json.loads(Path(arquivo).read_text(encoding="utf-8"))


def carregar(estado: dict, agente):
    """Põe as lembranças salvas em um agente recém-criado, e devolve esse agente.

    O estado não muda com o que o agente viver depois.
    """
    conferir(agente)
    if estado["instrucoes"] != agente.instrucoes:
        raise ValueError("as instruções mudaram desde que este agente foi salvo: seria outro")
    agente.memorias = copy.deepcopy(estado["memorias"])
    agente.diarios = copy.deepcopy(estado["diarios"])
    return agente


def trocar(estado: dict, parte: str) -> dict:
    """Outro estado, com uma parte nova. As outras continuam iguais."""
    if parte not in estado["memorias"]:
        raise ValueError(f"parte desconhecida: {parte}. Opções: {list(estado['memorias'])}")
    novo = copy.deepcopy(estado)
    novo["memorias"][parte], novo["diarios"][parte] = "", []
    novo["trocas"].append({"parte": parte, "depois_da_vida": estado["vidas_vividas"]})
    return novo


def comparar(uma: list[dict], outra: list[dict], situacao) -> dict:
    """Duas vidas no mesmo mundo, turno a turno, até a primeira decisão diferente.

    Cada turno é um dicionário com a `acao` e com o que o agente percebeu antes dela. `situacao`
    diz quais itens são essa percepção. Depois da primeira diferença, os dois já não vivem a mesma
    situação, e as decisões seguintes não se comparam uma a uma.
    """
    for n, (a, b) in enumerate(zip(uma, outra)):
        if any(a[k] != b[k] for k in situacao):
            raise ValueError(f"turno {n}: situações diferentes antes de qualquer decisão diferente")
        if a["acao"] != b["acao"]:
            return {"iguais_ate_ali": n, "turno": n, "situacao": {k: a[k] for k in situacao},
                    "acoes": [a["acao"], b["acao"]]}
    return {"iguais_ate_ali": min(len(uma), len(outra)), "turno": None}
