"""As quatro ferramentas do Plank.

    salvar(teseu, arquivo, vida=5)          # tudo o que faz este Teseu ser quem é, em um JSON
    estado = ler(arquivo)
    novo = trocar(estado, "critica")        # a parte nova entra com memória e diário em branco
    teseu = carregar(novo, cerebro, contador, anotar)
    comparar(turnos_de_um, turnos_do_outro) # a primeira decisão diferente entre duas vidas

Como as cinco partes usam o mesmo modelo de IA, o que torna uma parte única é só o que ela lembra.
Trocar uma parte é, na prática, apagar as lembranças dela.
"""

import copy
import json
from pathlib import Path

from organismo.partes import ORDEM, instrucoes
from organismo.teseu import Teseu

O_QUE_ELE_VIU = ("periodo", "chao_molhado", "frutas", "ultima_fruta", "sede", "energia_antes")


def salvar(teseu: Teseu, arquivo: Path, vida: int, trocas=()) -> dict:
    """Escreve o organismo inteiro. `vida` é a última que ele viveu. Nunca apaga um salvo antigo."""
    estado = {"vidas_vividas": vida, "semente": teseu.semente, "com_diario": teseu.com_diario,
              "diario_completo": teseu.diario_completo, "trocas": list(trocas),
              "instrucoes": {n: instrucoes(n, teseu.com_diario, teseu.diario_completo)
                             for n in ORDEM},
              "memorias": teseu.memorias, "diarios": teseu.diarios}
    arquivo.parent.mkdir(parents=True, exist_ok=True)
    with open(arquivo, "x") as f:  # "x": dá erro se o arquivo já existir
        f.write(json.dumps(estado, ensure_ascii=False, indent=2) + "\n")
    return copy.deepcopy(estado)


def ler(arquivo: Path) -> dict:
    return json.loads(Path(arquivo).read_text())


def carregar(estado: dict, cerebro, contador, anotar=lambda registro: None) -> Teseu:
    """Um Teseu novo, igual ao salvo. O estado não muda com o que este Teseu viver depois."""
    t = Teseu(cerebro, contador, estado["semente"], anotar, estado["com_diario"],
              estado["diario_completo"])
    if estado["instrucoes"] != {n: instrucoes(n, t.com_diario, t.diario_completo) for n in ORDEM}:
        raise ValueError("as instruções mudaram desde que este Teseu foi salvo: seria outro")
    t.memorias = {n: estado["memorias"][n] for n in ORDEM}
    t.diarios = {n: list(estado["diarios"][n]) for n in ORDEM}
    return t


def trocar(estado: dict, parte: str) -> dict:
    """Outro estado, com uma parte nova. As outras quatro continuam iguais."""
    if parte not in ORDEM:
        raise ValueError(f"parte desconhecida: {parte}. Opções: {ORDEM}")
    novo = copy.deepcopy(estado)
    novo["memorias"][parte], novo["diarios"][parte] = "", []
    novo["trocas"].append({"parte": parte, "depois_da_vida": estado["vidas_vividas"]})
    return novo


def comparar(uma: list[dict], outra: list[dict]) -> dict:
    """Duas vidas no mesmo clima, turno a turno.

    Até a primeira decisão diferente, os dois viram a mesma coisa. Depois dela, a energia e a sede
    já não são iguais, e as decisões seguintes não se comparam uma a uma.
    """
    for a, b in zip(uma, outra):
        if any(a[k] != b[k] for k in O_QUE_ELE_VIU):
            raise ValueError(f"turno {a['turno']}: situações diferentes, não é o mesmo clima")
        if a["acao"] != b["acao"]:
            return {"iguais_ate_ali": a["turno"], "turno": a["turno"], "dia": a["dia"],
                    "situacao": {k: a[k] for k in O_QUE_ELE_VIU}, "acoes": [a["acao"], b["acao"]]}
    return {"iguais_ate_ali": min(len(uma), len(outra)), "turno": None}
