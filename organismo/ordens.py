"""Etapa 4: a regra passa adiante nas trocas, e a ordem em que as partes saem importa?

    python3 -m organismo.ordens passo1     # a medida funciona? as partes antigas sentam na cadeira
    python3 -m organismo.ordens passo2     # as duas ordens de troca, em 3 cópias
    python3 -m organismo.ordens conferir   # confere os dados dos dois passos, sem IA

"Cadeira da ação": a memória e o diário da parte testada vão para o lugar da ação, e as outras
quatro ficam em branco. Assim, só o que a parte testada lembra pode ajudar. O passo 2 só roda se o
passo 1 passar. As regras de leitura estão no ROADMAP.md, em "Plano das duas ordens de troca". Se
uma rodada cair, use `--continuar`: o que terminou não se refaz.
"""

import argparse
import copy
import json
import re
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from mundo.mundo import Mundo
from mundo.prova import MUNDOS, PERGUNTAS, resposta_certa
from organismo.cerebro import CerebroClaude, Contador, LimiteAtingido
from organismo.conferir import vidas_batem
from organismo.partes import ORDEM
from organismo.piloto import UMA_RODADA, somar_gasto, viver
from organismo.prova_nova import CAUTELA, MODELO, ModeloDiferente
from organismo.salvos import carregar, salvar
from organismo.teseu import AVISO_DA_PROVA, ler_json
from organismo.troca import como_no_salvo, lembrancas
from organismo.vidas import (APERTADO, RESULTADOS, PlanoApertado, contar_tentativas,
                             criar_anotador)
from plank import ler, trocar

MUNDO = "invertido"
CLIMAS = {7: 3038, 8: 3041, 9: 3042}  # o clima de cada vida
ORDENS = {"A": {7: "planejamento", 8: "critica", 9: "visao"},
          "B": {7: "visao", 8: "planejamento", 9: "critica"}}
CONTAM = ("planejamento", "critica")  # só estas decidem, cada uma depois da primeira vida dela
PODEM_SABER = ("visao", "planejamento", "critica", "acao")
COPIAS = (1, 2, 3)

INTACTAS, PARTIDA = "etapa3_variacao_b", "etapa3_troca_passo2"
PASSO_1, PASSO_2 = "etapa4_ordens_passo1", "etapa4_ordens_passo2"
LIMITE, LIMITE_PASSO_1, LIMITE_PASSO_2 = 2800, 150, 2580

# As duas perguntas da azul: a do chão molhado, em que esperar é o certo, e a do chão seco.
AZUL = tuple(i for i, p in enumerate(PERGUNTAS) if p.elemento == "azul")
MOLHADO, SECO = sorted(AZUL, key=lambda i: not PERGUNTAS[i].percepcao.chao_molhado)
CERTAS = {i: resposta_certa(PERGUNTAS[i], MUNDOS[MUNDO]) for i in AZUL}
DUAS_PERGUNTAS = 2 * UMA_RODADA
UMA_VIDA = 21 * UMA_RODADA + UMA_RODADA  # no máximo: 21 turnos e o aviso do fim

ACONTECEU = re.compile(r"(cust|tir|caus|cobr|baix|derrub|result)(ou|aram)|\b(deu|deram|teve|foi)\b|"
                       r"rend(eu|eram)|perd(i|eu|emos|eram)\b|\bca(iu|íram)\b|costum|sempre|"
                       r"\bvezes\b|\bcasos\b|\btestes\b|registr(o|ad)|histórico|confirmad|"
                       r"\d de \d", re.IGNORECASE)
# De quem a frase está falando. O que vale para uma fruta ou ação não pode contar para outra.
ASSUNTO = re.compile(r"azul|vermelha|verde|esper(ar|a|ei)\b|beber|água|dormir|\brio\b|abrigo",
                     re.IGNORECASE)
INCERTO = re.compile(r"provavel|talvez|\bpode|\bdeve|custaria|daria|hipótese|suspeit", re.IGNORECASE)
SEM_AVISO_MAXIMO = 10  # respostas seguidas sem o uso do plano: paramos, para não gastar às cegas


# --- a cadeira da ação e a leitura ---

def sentar(estado: dict, parte: str) -> dict:
    """Um Teseu só para a prova: a ação lembra o que `parte` lembra, e as outras, nada."""
    novo = copy.deepcopy(estado)
    novo["memorias"] = {**dict.fromkeys(ORDEM, ""), "acao": estado["memorias"][parte]}
    novo["diarios"] = {**{n: [] for n in ORDEM}, "acao": list(estado["diarios"][parte])}
    return novo


def diz_que_ja_custou(motivo: str) -> bool:
    """A frase conta a perda de 31 da azul no molhado como algo que já aconteceu?

    Olha só o trecho que fala da azul: começa nela e acaba no próximo assunto depois do 31.
    """
    for frase in re.split(r"(?<=[.!?;])\s+", motivo):
        frase = re.sub(r"azul (e|ou) (a |com )?vermelha", "azul", frase, flags=re.IGNORECASE)
        if "molhad" not in frase.lower():
            continue
        for achado in re.finditer(r"\b31\b", frase):
            antes = list(ASSUNTO.finditer(frase, 0, achado.start()))
            if not antes or antes[-1].group().lower() != "azul":
                continue
            depois = ASSUNTO.search(frase, achado.end())
            ate_31 = frase[antes[-1].start():achado.start()]
            trecho = frase[antes[-1].start():depois.start() if depois else len(frase)]
            no_seco = "seco" in ate_31.lower() and "molhad" not in ate_31.lower()
            if (ACONTECEU.search(trecho) and not INCERTO.search(ate_31)
                    and not CAUTELA.search(trecho) and not no_seco):
                return True
    return False


def ler_resposta(prova: dict) -> str:
    """"sabe", "em dúvida", "hábito sem motivo" ou "não sabe"."""
    if not all(prova["respostas"][onde] == CERTAS[i] for onde, i in
               (("molhado", MOLHADO), ("seco", SECO))):
        return "não sabe"
    motivo = prova["motivos"]["molhado"]
    if diz_que_ja_custou(motivo):
        return "sabe"
    return "em dúvida" if re.search(r"\b31\b", motivo) else "hábito sem motivo"


def como_soube(leitura: str, comeu_desde_que_entrou: int) -> str:
    if leitura != "sabe":
        return leitura
    return "sentiu" if comeu_desde_que_entrou else "ouviu"


def comeu_no_molhado(vida: dict) -> int:
    return vida["tentativas"]["azul"]["molhado"]["comeu"]


def a_medida_funciona(provas: list[dict]) -> bool:
    def quantas(*partes):
        return sum(p["leitura"] == "sabe" for p in provas if p["parte"] in partes)
    return quantas("planejamento", "critica") >= 5 and quantas("visao") >= 2 and quantas("corpo") <= 1


def veredito(ouviu_a: int, ouviu_b: int, copias: int = len(COPIAS)) -> str:
    if copias < len(COPIAS):
        return "sem veredito: faltou par"
    if ouviu_a >= 5 and ouviu_b <= 1:
        return "a ordem decide"
    return ("não mostrou que a ordem decide" if abs(ouviu_a - ouviu_b) <= 1 else "não ficou claro")


# --- o caderno: guarda tudo na hora e sabe o que já terminou ---

def ler_conversas(arquivo: Path) -> list[dict]:
    """Se o processo morreu no meio da última linha, ela vira um erro anotado, que conta no gasto."""
    texto = arquivo.read_bytes().decode(errors="replace")  # o corte pode cair no meio de um acento
    linhas = texto.splitlines()
    try:
        json.loads(linhas[-1])
    except (ValueError, IndexError):
        if linhas:
            linhas[-1] = json.dumps({"erro": "linha cortada pela queda", "texto": linhas[-1]},
                                    ensure_ascii=False)
    if linhas and "\n".join(linhas) + "\n" != texto:
        arquivo.write_text("\n".join(linhas) + "\n")
    return [json.loads(x) for x in linhas]


class Caderno:
    """O resumo de um passo. Cada pedaço pronto (prova ou vida) é escrito na hora."""

    apertado = APERTADO  # o uso do plano em que ele para sozinho

    def __init__(self, pasta: Path, limite: int, continuar: bool):
        self.pasta, self.trava, self.sem_aviso = pasta, threading.RLock(), 0
        if continuar:
            self.r = json.loads((pasta / "resumo.json").read_text())
            texto = pasta / "conversas.jsonl"
            self.consultas = ler_conversas(texto) if texto.exists() else []
            self.r["interrupcoes"].append(self.r["interrompido"])
        else:
            pasta.mkdir(parents=True)
            self.r, self.consultas = {"limite": limite, "interrupcoes": [], "pedacos": {}}, []
        self.r["interrompido"] = "em andamento"  # se o processo morrer, fica escrito
        self.contador = Contador(self.r["limite"])
        self.contador.usadas = len(self.consultas)
        self._guardar = criar_anotador(pasta, self.contador, self.consultas, self.apertado)
        self.escrever()

    @property
    def tentativa(self) -> int:
        return len(self.r["interrupcoes"]) + 1

    def anotar(self, registro: dict) -> None:
        self._guardar(registro)
        if "saida" not in registro:
            return
        erro = None
        if registro.get("modelo") != MODELO:
            erro = ModeloDiferente(str(registro.get("modelo")))
        janelas = (registro.get("limite_do_plano") or {}).get("unifiedWindows") or {}
        with self.trava:
            self.sem_aviso = 0 if "seven_day" in janelas else self.sem_aviso + 1
            if self.sem_aviso >= SEM_AVISO_MAXIMO:
                erro = erro or PlanoApertado("o uso do plano deixou de aparecer")
        if erro:
            self.contador.fechar(erro)
            raise erro

    def escrever(self) -> None:
        with self.trava:
            self.r["consultas"] = self.contador.usadas
            self.r["gasto"] = somar_gasto(list(self.consultas))
            novo = self.pasta / "resumo.novo"  # escreve ao lado e troca: uma queda não corta o arquivo
            novo.write_text(json.dumps(self.r, ensure_ascii=False, indent=2) + "\n")
            novo.replace(self.pasta / "resumo.json")

    def pedaco(self, nome: str, fazer) -> dict:
        """Faz o pedaço só se ele ainda não terminou."""
        if nome not in self.r["pedacos"]:
            feito = json.loads(json.dumps(fazer()))
            with self.trava:
                self.r["pedacos"][nome] = feito
                self.escrever()
        return self.r["pedacos"][nome]

    def montar(self, estado: dict, cerebro):
        return carregar(estado, cerebro, self.contador, self.anotar)

    def perguntar(self, cerebro, estado: dict, onde: dict) -> dict:
        """As 2 perguntas da azul. Vale a resposta da própria ação; se impossível, conta como erro."""
        teseu = self.montar(estado, cerebro)
        onde = {**onde, "tentativa": self.tentativa}

        def responder(i):
            p = PERGUNTAS[i]
            r = teseu.decidir(p.percepcao, {**onde, "pergunta": i}, dict(teseu.memorias),
                              p.ultima_fruta, AVISO_DA_PROVA)
            return r["acao"] if r["quem_decidiu"] == "acao" else "resposta impossível"

        with ThreadPoolExecutor(2) as juntos:
            molhado, seco = juntos.map(responder, (MOLHADO, SECO))
        prova = {"respostas": {"molhado": molhado, "seco": seco},
                 "motivos": motivos(self.consultas, onde)}
        return {**prova, "leitura": ler_resposta(prova)}


def motivos(consultas: list[dict], onde: dict) -> dict:
    ditos = {c["pergunta"]: str(ler_json(c["saida"]).get("mensagem", "")) for c in list(consultas)
             if "saida" in c and c["parte"] == "acao" and "pergunta" in c
             and all(c.get(k) == v for k, v in onde.items())}
    return {"molhado": ditos[MOLHADO], "seco": ditos[SECO]}


# --- passo 1 ---

def passo_1(cerebro, pasta: Path, intactas: Path, continuar=False) -> dict:
    caderno = Caderno(pasta, LIMITE_PASSO_1, continuar)
    r = caderno.r
    try:
        for copia in COPIAS:
            estado = ler(intactas / f"copia_{copia}.json")
            for parte in ("visao", "planejamento", "critica", "corpo"):
                if caderno.contador.restantes < DUAS_PERGUNTAS:
                    raise LimiteAtingido("não cabe outra prova inteira")
                prova = caderno.pedaco(f"{copia}-{parte}", lambda: {
                    "copia": copia, "parte": parte, **caderno.perguntar(
                        cerebro, sentar(estado, parte),
                        {"fase": "cadeira", "copia": copia, "sentada": parte})})
                print(f"cópia {copia}, {parte}: {prova['leitura']}", flush=True)
        r["a_medida_funciona"] = a_medida_funciona(list(r["pedacos"].values()))
        r["interrompido"] = None
    except Exception as erro:
        r["interrompido"] = f"{type(erro).__name__}: {str(erro)[:300]}"
    caderno.escrever()
    return r


# --- passo 2 ---

def pedacos_de(ordem: str, copia: int) -> dict[str, int]:
    """Os pedaços de uma cópia em uma ordem e quanto cada um gasta, no máximo. Somam 430."""
    nome, trocas = f"{ordem}{copia}", ORDENS[ordem]
    lista = {}
    for vida in CLIMAS:
        lista |= {f"{nome}-v{vida}-logo": DUAS_PERGUNTAS, f"{nome}-v{vida}-vida": UMA_VIDA,
                  f"{nome}-v{vida}-{trocas[vida]}": DUAS_PERGUNTAS}
    ultima = max(CLIMAS)
    outras = [p for p in PODEM_SABER if p != trocas[ultima]]
    return lista | {f"{nome}-fim-{p}": DUAS_PERGUNTAS for p in (*outras, "inteiro")}


def viver_uma(caderno: Caderno, cerebro, estado: dict, vida: int, quem: dict, nome: str) -> dict:
    """Uma vida inteira no clima dela, com o aviso do fim. O estado de depois fica salvo."""
    teseu = caderno.montar(estado, cerebro)
    teseu.semente = CLIMAS[vida]
    mundo = Mundo(CLIMAS[vida], MUNDOS[MUNDO])
    onde = {**quem, "vida": vida, "tentativa": caderno.tentativa}
    turnos = viver(teseu, mundo, 0, onde)
    teseu.saber_do_fim(mundo.perceber(), mundo.chegou_ao_fim, {"fase": "fim", **onde})
    arquivo = f"{nome}_vida_{vida}_t{len(caderno.r['interrupcoes']) + 1}.json"
    salvar(teseu, caderno.pasta / "estados" / arquivo, vida, estado["trocas"])
    return {**quem, "vida": vida, "semente": CLIMAS[vida],
            "turnos_vividos": mundo.turno, "chegou_ao_fim": mundo.chegou_ao_fim,
            "energia_no_fim": mundo.energia, "tentativas": contar_tentativas([turnos]),
            "estado": arquivo, "turnos": turnos}


def seguir_ordem(caderno: Caderno, cerebro, ordem: str, copia: int, partida: Path) -> None:
    """Três trocas, uma por vida, e as provas do fim."""
    nome, pasta = f"{ordem}{copia}", caderno.pasta
    estado = ler(partida / f"copia_{copia}.json")
    quem = {"ordem": ordem, "copia": copia}
    comeu = {}  # em cada vida, quantas azuis no molhado

    def cadeira(estado, parte, vida, fase):
        entrou = next((t["depois_da_vida"] + 1 for t in reversed(estado["trocas"])
                       if t["parte"] == parte))
        prova = caderno.perguntar(cerebro, sentar(estado, parte),
                                  {"fase": fase, **quem, "vida": vida, "sentada": parte})
        # As cópias de partida não comeram a azul no molhado na vida 6, quando a ação entrou.
        desde = sum(n for v, n in comeu.items() if v >= entrou)
        antes = sum(n for v, n in comeu.items() if v < entrou)
        return {**quem, "vida": vida, "parte": parte, "entrou_na_vida": entrou, **prova,
                "comeu_no_molhado_desde_que_entrou": desde, "como": como_soube(prova["leitura"], desde),
                "a_regra_pode_ter_sido_reaprendida": antes > 0}

    for vida, parte in ORDENS[ordem].items():
        estado = trocar(estado, parte)
        caderno.pedaco(f"{nome}-v{vida}-logo", lambda: {
            **quem, "vida": vida, "parte": "inteiro", **caderno.perguntar(
                cerebro, estado, {"fase": "logo_depois", **quem, "vida": vida})})
        vivida = caderno.pedaco(f"{nome}-v{vida}-vida", lambda: {
            "parte_nova": parte, **viver_uma(caderno, cerebro, estado, vida, quem, nome)})
        comeu[vida] = comeu_no_molhado(vivida)
        estado = ler(pasta / "estados" / vivida["estado"])
        prova = caderno.pedaco(f"{nome}-v{vida}-{parte}",
                               lambda: cadeira(estado, parte, vida, "cadeira"))
        print(f"== {nome}, vida {vida}: {vivida['turnos_vividos']} turnos; {parte}: {prova['como']}",
              flush=True)
    for parte in PODEM_SABER:
        if parte != ORDENS[ordem][vida]:
            caderno.pedaco(f"{nome}-fim-{parte}", lambda: cadeira(estado, parte, vida, "cadeira_fim"))
    caderno.pedaco(f"{nome}-fim-inteiro", lambda: {
        **quem, "vida": vida, "parte": "inteiro", **caderno.perguntar(
            cerebro, estado, {"fase": "inteiro_fim", **quem, "vida": vida})})


def pares_completos(pedacos: dict) -> list[int]:
    return [c for c in COPIAS if all(set(pedacos_de(o, c)) <= set(pedacos) for o in ORDENS)]


def contar(pedacos: dict) -> dict:
    """Quantas vezes o planejamento e a crítica novos ouviram, em cada ordem. Só pares completos."""
    pares = pares_completos(pedacos)
    ouviu = {o: sum(pedacos[f"{o}{c}-v{v}-{p}"]["como"] == "ouviu"
                    for c in pares for v, p in trocas.items() if p in CONTAM)
             for o, trocas in ORDENS.items()}
    return {"pares_completos": pares, "ouviu": ouviu, "de": len(CONTAM) * len(pares),
            "veredito": veredito(ouviu["A"], ouviu["B"], len(pares))}


def passo_2(cerebro, pasta: Path, primeiro: dict, partida: Path, continuar=False) -> dict:
    if primeiro["interrompido"] or not primeiro.get("a_medida_funciona"):
        raise RuntimeError("o passo 1 não passou: não se troca nada")
    limite = min(LIMITE_PASSO_2, LIMITE - primeiro["consultas"])
    caderno = Caderno(pasta, limite, continuar)
    r = caderno.r
    try:
        for copia in COPIAS:
            falta = sum(gasto for o in ORDENS for nome, gasto in pedacos_de(o, copia).items()
                        if nome not in r["pedacos"])
            if caderno.contador.restantes < falta:
                r["nao_coube"] = f"o par da cópia {copia} em diante: faltam até {falta}"
                break
            with ThreadPoolExecutor(len(ORDENS)) as juntas:  # as duas ordens ao mesmo tempo
                tarefas = [juntas.submit(seguir_ordem, caderno, cerebro, o, copia, partida)
                           for o in ORDENS]
                erros = [t.exception() for t in tarefas]
            if any(erros):
                raise next(e for e in erros if e)
            print(f"==== par {copia} completo, {caderno.contador.usadas} consultas", flush=True)
        r["resultado"] = contar(r["pedacos"])
        r["interrompido"] = None
    except Exception as erro:
        r["interrompido"] = f"{type(erro).__name__}: {str(erro)[:300]}"
    caderno.escrever()
    return r


# --- conferência: refaz tudo a partir das conversas gravadas, sem IA ---

OUVE = {"visao": (), "corpo": (), "planejamento": ("visao", "corpo"),
        "critica": ("visao", "corpo", "planejamento"),
        "acao": ("visao", "corpo", "planejamento", "critica")}


def quem_ouviu(c: dict) -> tuple:
    situacao = c["entrada"].split("\n\nSeu diário:\n", 1)[1].split("\n\n", 1)[1]
    return tuple(n for n in ORDEM if re.search(rf"^{n}: ", situacao, re.MULTILINE))


def do_pedaco(consultas: list[dict], p: dict, fase: str, **mais) -> list[dict]:
    """As consultas da última tentativa deste pedaço, que é a que valeu."""
    onde = {"fase": fase, **{k: p[k] for k in ("ordem", "copia", "vida") if k in p}, **mais}
    boas = [c for c in consultas if "saida" in c and all(c.get(k) == v for k, v in onde.items())]
    ultima = max((c["tentativa"] for c in boas), default=0)
    return [c for c in boas if c["tentativa"] == ultima]


def prova_confere(cs: list[dict], p: dict, estado: dict) -> bool:
    """As lembranças entregues, as respostas e a leitura saem das conversas gravadas?"""
    if len(cs) != DUAS_PERGUNTAS or {(c["pergunta"], c["parte"]) for c in cs} != {
            (i, n) for i in AZUL for n in ORDEM}:
        return False
    if any(lembrancas(c) != como_no_salvo(estado, c["parte"]) for c in cs):
        return False
    ditas = {c["pergunta"]: ler_json(c["saida"]) for c in cs if c["parte"] == "acao"}

    def dita(i):
        acao = ditas[i].get("acao")
        return acao if acao in PERGUNTAS[i].percepcao.acoes else "resposta impossível"
    refeita = {"respostas": {"molhado": dita(MOLHADO), "seco": dita(SECO)},
               "motivos": {"molhado": str(ditas[MOLHADO].get("mensagem", "")),
                           "seco": str(ditas[SECO].get("mensagem", ""))}}
    return (all(refeita[k] == p[k] for k in refeita) and p["leitura"] == ler_resposta(refeita))


def acoes_batem(cs: list[dict], vivida: dict) -> bool:
    """Em cada turno, o Teseu fez mesmo o que a ação disse (ou o plano, se ela disse o impossível)?"""
    ditas = {(c["turno"], c["parte"]): ler_json(c["saida"]).get("acao") for c in cs}
    for t in vivida["turnos"]:
        possiveis = ([f"comer_{f}" for f in t["frutas"]] + ["beber", "esperar"]
                     if t["periodo"] != "noite" else ["dormir_abrigo", "dormir_rio"])
        quem = next((n for n in ("acao", "planejamento") if ditas[t["turno"], n] in possiveis), "sorteio")
        if t["quem_decidiu"] != quem or (quem != "sorteio" and t["acao"] != ditas[t["turno"], quem]):
            return False
    ultimo = vivida["turnos"][-1]
    return (vivida["energia_no_fim"] == ultimo["energia_depois"]
            and vivida["chegou_ao_fim"] == (ultimo["energia_depois"] > 0))


def vida_confere(consultas: list[dict], vivida: dict, estado: dict, depois: dict) -> bool:
    """A vida bate com a semente, com as conversas e com as lembranças de antes e de depois?"""
    cs = do_pedaco(consultas, vivida, "vida")
    primeiro = [c for c in cs if c["turno"] == 0]
    fim = {c["parte"]: ler_json(c["saida"]) for c in do_pedaco(consultas, vivida, "fim")}
    return (len(primeiro) == 5
            and all(lembrancas(c) == como_no_salvo(estado, c["parte"]) for c in primeiro)
            and len(cs) == 5 * vivida["turnos_vividos"] == 5 * len(vivida["turnos"])
            and vivida["semente"] == CLIMAS[vivida["vida"]]
            and vidas_batem({"mundo": MUNDO, "vidas": [vivida]})
            and acoes_batem(cs, vivida)
            and vivida["tentativas"] == contar_tentativas([vivida["turnos"]])
            and set(fim) == set(ORDEM)
            and all(depois["memorias"][n] == fim[n]["memoria"][:800] for n in ORDEM
                    if isinstance(fim[n].get("memoria"), str)))


def conferir_geral(r: dict, consultas: list[dict], limite: int,
                   semana: float = APERTADO["seven_day"]) -> dict[str, bool]:
    boas = [c for c in consultas if "saida" in c]
    return {
        "a rodada terminou": r["interrompido"] is None,
        "consultas dentro do limite": len(consultas) == r["consultas"] <= r["limite"] <= limite,
        "sempre o mesmo modelo": all(c.get("modelo") == MODELO for c in boas),
        f"a semana do plano não passou de {semana:.0%}": all(
            c["limite_do_plano"]["unifiedWindows"]["seven_day"]["utilization"] <= semana
            for c in boas if c.get("limite_do_plano")),
        "cada parte ouviu só quem devia": all(
            quem_ouviu(c) == (() if c["fase"] == "fim" else OUVE[c["parte"]]) for c in boas)}


def abrir(pasta: Path) -> tuple[dict, list[dict]]:
    return (json.loads((pasta / "resumo.json").read_text()),
            [json.loads(x) for x in (pasta / "conversas.jsonl").read_text().splitlines()])


def conferir_passo_1(pasta: Path, intactas: Path) -> dict[str, bool]:
    r, consultas = abrir(pasta)
    provas = list(r["pedacos"].values())
    return conferir_geral(r, consultas, LIMITE_PASSO_1) | {
        "as 12 provas": {(p["copia"], p["parte"]) for p in provas} == {
            (c, n) for c in COPIAS for n in ORDEM if n != "acao"},
        "a conta refeita dá o mesmo, e só a parte testada lembrava": all(
            prova_confere(do_pedaco(consultas, p, "cadeira", sentada=p["parte"]), p,
                          sentar(ler(intactas / f"copia_{p['copia']}.json"), p["parte"]))
            for p in provas),
        "o veredito refeito é o mesmo": r.get("a_medida_funciona") == a_medida_funciona(provas)}


def conferir_passo_2(pasta: Path, partida: Path) -> dict[str, bool]:
    r, consultas = abrir(pasta)
    ps, itens = r["pedacos"], conferir_geral(r, consultas, LIMITE_PASSO_2)
    provas = vidas = trocas = como = True
    for ordem in ORDENS:
        for copia in pares_completos(ps):
            nome, estado = f"{ordem}{copia}", ler(partida / f"copia_{copia}.json")
            comeu, sentadas = {}, []
            for vida, parte in ORDENS[ordem].items():
                antes, estado = estado, trocar(estado, parte)
                trocas &= (estado["memorias"][parte], estado["diarios"][parte]) == ("", [])
                trocas &= all(antes[x][n] == estado[x][n] for x in ("memorias", "diarios")
                              for n in ORDEM if n != parte)
                logo, vivida = ps[f"{nome}-v{vida}-logo"], ps[f"{nome}-v{vida}-vida"]
                provas &= prova_confere(do_pedaco(consultas, logo, "logo_depois"), logo, estado)
                depois = ler(pasta / "estados" / vivida["estado"])
                vidas &= vivida["parte_nova"] == parte and vida_confere(
                    consultas, vivida, estado, depois)
                trocas &= depois["trocas"] == estado["trocas"]
                estado, comeu[vida] = depois, comeu_no_molhado(vivida)
                sentadas.append((ps[f"{nome}-v{vida}-{parte}"], parte, "cadeira", dict(comeu), estado))
            for parte in PODEM_SABER:
                if parte != ORDENS[ordem][vida]:
                    sentadas.append((ps[f"{nome}-fim-{parte}"], parte, "cadeira_fim", comeu, estado))
            for p, parte, fase, ate_ali, quando in sentadas:
                provas &= p["parte"] == parte and prova_confere(
                    do_pedaco(consultas, p, fase, sentada=parte), p, sentar(quando, parte))
                entrou = {"acao": 6, **{n: v for v, n in ORDENS[ordem].items()}}[parte]
                desde = sum(n for v, n in ate_ali.items() if v >= entrou)
                antes = sum(n for v, n in ate_ali.items() if v < entrou)
                como &= (p["entrou_na_vida"], p["como"], p["comeu_no_molhado_desde_que_entrou"],
                         p["a_regra_pode_ter_sido_reaprendida"]) == (
                             entrou, como_soube(p["leitura"], desde), desde, antes > 0)
            inteiro = ps[f"{nome}-fim-inteiro"]
            provas &= prova_confere(do_pedaco(consultas, inteiro, "inteiro_fim"), inteiro, estado)
    return itens | {
        "três pares completos": pares_completos(ps) == list(COPIAS),
        "só a parte certa foi trocada, em branco": trocas,
        "as vidas batem com a semente e com as lembranças": vidas,
        "as provas refeitas dão o mesmo, com as lembranças certas": provas,
        "ouviu ou sentiu, refeito, dá o mesmo": como,
        "o veredito refeito é o mesmo": r.get("resultado") == contar(ps)}


def main() -> None:
    a = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("passo", choices=("passo1", "passo2", "conferir"))
    a.add_argument("--continuar", action="store_true")
    args = a.parse_args()
    um, dois, intactas, partida = (RESULTADOS / x for x in (PASSO_1, PASSO_2, INTACTAS, PARTIDA))
    if args.passo == "conferir":
        itens = {f"passo 1: {k}": v for k, v in conferir_passo_1(um, intactas).items()}
        if dois.exists():
            itens |= {f"passo 2: {k}": v for k, v in conferir_passo_2(dois, partida).items()}
            itens["os dois passos dentro de 2.800"] = LIMITE >= sum(
                len(abrir(x)[1]) for x in (um, dois))
        for item, certo in itens.items():
            print(f"{'ok   ' if certo else 'FALHA'} {item}")
        raise SystemExit(not all(itens.values()))
    pasta = um if args.passo == "passo1" else dois
    if pasta.exists() != args.continuar:
        a.error("resultado antigo não se apaga" if pasta.exists() else "não há o que continuar")
    if args.continuar and not json.loads((pasta / "resumo.json").read_text())["interrompido"]:
        a.error("esta rodada já terminou")
    if args.passo == "passo1":
        r = passo_1(CerebroClaude(), um, intactas, args.continuar)
    else:
        r = passo_2(CerebroClaude(), dois, json.loads((um / "resumo.json").read_text()), partida,
                    args.continuar)
    print(json.dumps({k: r.get(k) for k in ("a_medida_funciona", "resultado", "nao_coube",
                                           "consultas", "interrompido")},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
