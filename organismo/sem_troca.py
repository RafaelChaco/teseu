"""Etapa 4, última rodada: sem trocar nenhuma parte, o Teseu também perde a regra da azul?

    python3 -m organismo.sem_troca rodar      # 3 cópias vivem as vidas 7 a 9, sem troca
    python3 -m organismo.sem_troca conferir   # refaz tudo a partir das conversas, sem IA
    python3 -m organismo.sem_troca comidas    # mostra cada azul comida no molhado, para eu ler
    python3 -m organismo.sem_troca duvidas    # mostra quem escreveu "nunca testada", para eu ler

As regras de leitura estão no ROADMAP.md, em "Plano da última rodada". Se a rodada cair, use
`rodar --continuar`. Aqui nada se refaz, nem no meio de uma vida: as respostas já gravadas são
reaproveitadas, e a vida segue do ponto em que parou.
"""

import argparse
import fcntl
import json
import re
import shutil
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from organismo.cerebro import CerebroClaude, Contador
from organismo.ordens import (CLIMAS, COPIAS, DUAS_PERGUNTAS, ORDENS, PARTIDA, PASSO_2,
                              PODEM_SABER, UMA_VIDA, Caderno, abrir, comeu_no_molhado,
                              conferir_geral, do_pedaco, prova_confere, sentar, vida_confere,
                              viver_uma)
from organismo.teseu import Teseu, ler_json
from organismo.vidas import RESULTADOS
from plank.plank import ler

NOME = "etapa4_sem_troca"
SEM_TROCA = "sem_troca"  # o que vai no lugar da ordem, nas conversas
APROVADO = 1300  # o gasto que o Rafael aprovou
PERDIDAS = 15  # se o processo morrer, até 15 respostas a caminho gastam e não ficam gravadas
LIMITE = APROVADO - PERDIDAS
NAO_CONTINUA = ("ModeloDiferente", "CreditosLigados")  # nestes casos, parar e mostrar ao Rafael
SEMANA = 0.45  # a parada que valeu nesta rodada, por decisão do Rafael. Só serve para conferi-la:
# com a rodada terminada, a parada voltou aos 0.35 de `vidas.py`, aqui também


# --- continuar sem refazer ---

def quando(c: dict) -> tuple:
    """O que identifica uma pergunta: quem respondeu e em que momento."""
    return tuple(c.get(k) for k in ("fase", "copia", "vida", "sentada", "turno", "pergunta", "parte"))


class CadernoQueRetoma(Caderno):
    """Um caderno que nunca pergunta de novo o que já foi respondido."""

    tentativa = 1  # as respostas de antes e de depois de uma queda são da mesma tentativa

    def __init__(self, pasta: Path, limite: int, continuar: bool):
        pasta.parent.mkdir(parents=True, exist_ok=True)
        # Dois processos na mesma rodada gastariam em dobro. O segundo para aqui.
        self.cadeado = open(pasta.with_suffix(".trava"), "w")
        try:
            fcntl.flock(self.cadeado, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            self.cadeado.close()
            raise RuntimeError("esta rodada já está aberta em outro processo") from None
        super().__init__(pasta, limite, continuar)
        # Cada morte do processo pode ter gasto até 15 sem gravar. Elas saem do limite.
        self.contador.limite -= PERDIDAS * self.r["interrupcoes"].count("em andamento")

    def montar(self, estado, cerebro):
        teseu = super().montar(estado, cerebro)
        gravadas = {quando(c): c for c in list(self.consultas) if "saida" in c}
        perguntar = teseu._consultar

        def consultar(parte, situacao, memorias, onde):
            velha = gravadas.get(quando({**onde, "parte": parte}))
            if velha is None:
                return perguntar(parte, situacao, memorias, onde)

            def repetir(_, entrada):
                if entrada != velha["entrada"]:
                    raise RuntimeError("a conversa gravada não bate com a vida refeita")
                return velha["saida"], {}
            # Um Teseu de mentira só relê a resposta gravada. Não consulta ninguém nem gasta.
            eco = Teseu(repetir, Contador(2), teseu.semente, com_diario=teseu.com_diario,
                        diario_completo=teseu.diario_completo)
            eco.diarios = teseu.diarios
            return eco._consultar(parte, situacao, memorias, onde)
        teseu._consultar = consultar
        return teseu


# --- a rodada ---

def fase(momento: str, parte: str) -> str:
    """O nome da prova nas conversas. "fim" sozinho é o aviso do fim da vida, não uma prova."""
    return f"{'inteiro' if parte == 'inteiro' else 'cadeira'}_{momento}"


def pedacos_de(copia: int) -> dict[str, int]:
    """Os pedaços de uma cópia e quanto cada um gasta, no máximo. Somam 420."""
    return {**{f"S{copia}-antes-{p}": DUAS_PERGUNTAS for p in PODEM_SABER},
            **{f"S{copia}-v{v}-vida": UMA_VIDA for v in CLIMAS},
            **{f"S{copia}-fim-{p}": DUAS_PERGUNTAS for p in (*PODEM_SABER, "inteiro")}}


def seguir_copia(caderno: Caderno, cerebro, copia: int, partida: Path) -> None:
    """Prova as quatro partes, vive as três vidas sem trocar nada e prova de novo."""
    nome, quem = f"S{copia}", {"ordem": SEM_TROCA, "copia": copia}
    estado = ler(partida / f"copia_{copia}.json")

    def provar(momento, partes):
        for parte in partes:
            quem_senta = {} if parte == "inteiro" else {"sentada": parte}
            onde = {"fase": fase(momento, parte), **quem, "vida": estado["vidas_vividas"], **quem_senta}
            prova = caderno.pedaco(f"{nome}-{momento}-{parte}", lambda: {
                **quem, "vida": estado["vidas_vividas"], "parte": parte, **caderno.perguntar(
                    cerebro, sentar(estado, parte) if quem_senta else estado, onde)})
            print(f"{nome}, {momento}, {parte}: {prova['leitura']}", flush=True)

    provar("antes", PODEM_SABER)
    for vida in CLIMAS:
        vivida = caderno.pedaco(f"{nome}-v{vida}-vida", lambda: viver_uma(
            caderno, cerebro, estado, vida, quem, nome))
        estado = ler(caderno.pasta / "estados" / vivida["estado"])
        print(f"== {nome}, vida {vida}: {vivida['turnos_vividos']} turnos, azul no molhado: "
              f"{comeu_no_molhado(vivida)}", flush=True)
    provar("fim", (*PODEM_SABER, "inteiro"))


def leitura(comeram: int, completas: int) -> str:
    if completas < len(COPIAS):
        return "sem conclusão: faltou cópia"
    if comeram >= 2:
        return "o tempo já basta para o Teseu voltar a errar"
    return ("acontece sem troca, mas não dá para dizer se menos do que com troca" if comeram
            else "pista de que a troca pesa")


def contar(pedacos: dict) -> dict:
    """A medida principal e quantas partes sabiam antes e no fim. Só cópias completas."""
    completas = [c for c in COPIAS if set(pedacos_de(c)) <= set(pedacos)]
    comeu = {str(c): sum(comeu_no_molhado(pedacos[f"S{c}-v{v}-vida"]) for v in CLIMAS)
             for c in completas}
    sabiam = {q: sum(pedacos[f"S{c}-{q}-{p}"]["leitura"] == "sabe"
                     for c in completas for p in PODEM_SABER) for q in ("antes", "fim")}
    comeram = sum(n > 0 for n in comeu.values())
    return {"copias_completas": completas, "azul_no_molhado": comeu, "copias_que_comeram": comeram,
            "partes_que_sabiam": sabiam, "de": len(PODEM_SABER) * len(completas),
            "leitura": leitura(comeram, len(completas))}


def rodar(cerebro, pasta: Path, partida: Path, continuar=False, limite=LIMITE) -> dict:
    caderno = CadernoQueRetoma(pasta, limite, continuar)
    r = caderno.r
    try:
        with ThreadPoolExecutor(len(COPIAS)) as juntas:
            tarefas = [juntas.submit(seguir_copia, caderno, cerebro, c, partida) for c in COPIAS]
            erros = [e for e in [t.exception() for t in tarefas] if e]
        r["interrompido"] = f"{type(erros[0]).__name__}: {str(erros[0])[:300]}" if erros else None
    finally:
        r["resultado"] = contar(r["pedacos"])
        caderno.escrever()
        caderno.cadeado.close()
    return r


# --- conferência, sem IA ---

def conferir(pasta: Path, partida: Path) -> dict[str, bool]:
    r, consultas = abrir(pasta)
    ps, boas = r["pedacos"], [c for c in consultas if "saida" in c]
    provas = vidas = sem_troca = True
    completas = [c for c in COPIAS if set(pedacos_de(c)) <= set(ps)]
    for copia in completas:
        inicio = estado = ler(partida / f"copia_{copia}.json")

        def confere(momento, parte):
            p, inteiro = ps[f"S{copia}-{momento}-{parte}"], parte == "inteiro"
            cs = do_pedaco(consultas, p, fase(momento, parte), **({} if inteiro else {"sentada": parte}))
            return p["parte"] == parte and prova_confere(
                cs, p, estado if inteiro else sentar(estado, parte))
        provas &= all(confere("antes", p) for p in PODEM_SABER)
        for vida in CLIMAS:
            vivida = ps[f"S{copia}-v{vida}-vida"]
            depois = ler(pasta / "estados" / vivida["estado"])
            vidas &= vivida["vida"] == vida and vida_confere(consultas, vivida, estado, depois)
            sem_troca &= depois["trocas"] == inicio["trocas"]
            estado = depois
        provas &= all(confere("fim", p) for p in (*PODEM_SABER, "inteiro"))
    return conferir_geral(r, consultas, APROVADO, SEMANA) | {
        "três cópias completas": completas == list(COPIAS),
        "nenhuma parte foi trocada": sem_troca,
        "as vidas batem com a semente e com as lembranças": vidas,
        "as provas refeitas dão o mesmo, com as lembranças certas": provas,
        "nenhuma pergunta foi respondida duas vezes": len({quando(c) for c in boas}) == len(boas),
        "refeita inteira só com as conversas, a rodada é a mesma": refazer(pasta, partida) == {
            k: {**p, "estado": None} for k, p in ps.items()},
        "o resultado refeito é o mesmo": r.get("resultado") == contar(ps)}


def refazer(pasta: Path, partida: Path) -> dict:
    """Vive tudo de novo só com as respostas gravadas. Cada entrada precisa sair igual."""
    with tempfile.TemporaryDirectory() as t:
        outra = Path(t) / "refeita"
        outra.mkdir()
        shutil.copy(pasta / "conversas.jsonl", outra)
        (outra / "resumo.json").write_text(json.dumps({
            "limite": len(abrir(pasta)[1]), "interrupcoes": [], "interrompido": "conferência", "pedacos": {}}))
        # Limite já gasto e nenhum cérebro: qualquer pergunta nova para tudo.
        r = rodar(None, outra, partida, continuar=True)
        return {k: {**p, "estado": None} for k, p in json.loads(json.dumps(r["pedacos"])).items()}


# --- material para a leitura: o programa acha, eu leio ---

DUVIDA = re.compile(r"nunca|n[ãa]o (foi |foram |est[áa] |é )?(test|confirm|reconfirm|observ|prov)|"
                    r"sem (teste|confirm|dado|registro)|ainda (sem|n[ãa]o)|pendente|pend[êe]nc|"
                    r"reconfirm|falta|lacuna|test(ar|e)\b|a confirmar|incert|d[úu]vid|hip[óo]tese|"
                    r"desconhecid|a causa|n[ãa]o sei|\bs[óo] (1|um|uma)\b", re.IGNORECASE)
PERDA = re.compile(r"\b31\b|mort|fatal|mat(ou|a)\b", re.IGNORECASE)


def frases_da_azul(memoria: str, filtro: re.Pattern) -> list[str]:
    """As frases sobre a azul e o chão molhado que passam no filtro."""
    return [f.strip() for f in re.split(r"(?<=[.!?])\s+|\n", memoria)
            if re.search("azul", f, re.I) and re.search("molhad", f, re.I) and filtro.search(f)]


def historias(pasta: Path, partida: Path) -> dict[tuple, list[tuple]]:
    """Para cada parte de cada história, o que ela escreveu na memória, em ordem.

    Uma parte que sai e a que entra no lugar são duas. Só conta quem viveu ao menos uma vida.
    """
    linhas = {}
    consultas = [c for c in abrir(pasta)[1] if "saida" in c and c["fase"] in ("vida", "fim")
                 and c["parte"] in PODEM_SABER]
    for c in sorted(consultas, key=lambda c: (c["ordem"], c["copia"], c["vida"], c.get("turno", 99))):
        entrou = {p: v for v, p in ORDENS.get(c["ordem"], {}).items()}.get(c["parte"], 99)
        qual = "nova" if c["vida"] >= entrou else "antiga"
        chave = (c["ordem"], c["copia"], c["parte"], qual)
        if chave not in linhas:
            antes = ler(partida / f"copia_{c['copia']}.json")["memorias"][c["parte"]]
            linhas[chave] = [("partida", antes if qual == "antiga" else "")]
        memoria = ler_json(c["saida"]).get("memoria")
        if isinstance(memoria, str):
            linhas[chave].append((f"v{c['vida']} t{c.get('turno', 'fim')}", memoria[:800]))
    return linhas


def mostrar_duvidas(pasta: Path, partida: Path) -> None:
    """Por parte: a primeira e a última frase com a perda e todas as de dúvida, sem repetir.

    O programa não decide nada: o 31 de uma frase pode ser da vermelha. Quem decide é a leitura.
    """
    for chave, memorias in historias(pasta, partida).items():
        com_perda = [(q, f) for q, m in memorias for f in frases_da_azul(m, PERDA)]
        print(f"\n### {chave}: {len(memorias)} memórias")
        for nome, achado in (("primeira", com_perda[:1]), ("última", com_perda[-1:])):
            for q, f in achado:
                print(f"  {nome} frase com 31 ou morte, {q}: {f}")
        vistas = set()
        for q, m in memorias:
            for f in frases_da_azul(m, DUVIDA):
                if f not in vistas:
                    vistas.add(f)
                    print(f"  dúvida, {q}: {f}")


def mostrar_comidas(pasta: Path) -> None:
    r, consultas = abrir(pasta)
    for nome, p in sorted(r["pedacos"].items()):
        for t in p.get("turnos", []):
            if not (t["acao"] == "comer_azul" and t["chao_molhado"]):
                continue
            print(f"\n### {nome}, turno {t['turno']}, energia {t['energia_antes']}, {t['variacao']:+d}")
            for c in do_pedaco(consultas, p, "vida", turno=t["turno"]):
                dito = ler_json(c["saida"])
                print(f"- {c['parte']}: {dito.get('acao', '')} | {dito.get('mensagem')}")
                if c["parte"] == "acao":
                    print("  RECEBEU:", c["entrada"].split("\n\nEst", 1)[0])


def main() -> None:
    a = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("passo", choices=("rodar", "conferir", "comidas", "duvidas"))
    a.add_argument("--continuar", action="store_true")
    args = a.parse_args()
    pasta, partida, trocadas = RESULTADOS / NOME, RESULTADOS / PARTIDA, RESULTADOS / PASSO_2
    if args.passo == "conferir":
        itens = conferir(pasta, partida)
        for item, certo in itens.items():
            print(f"{'ok   ' if certo else 'FALHA'} {item}")
        raise SystemExit(not all(itens.values()))
    if args.passo in ("comidas", "duvidas"):
        for onde in filter(Path.exists, (pasta, trocadas)):
            print(f"\n===== {onde.name}")
            if args.passo == "comidas":
                mostrar_comidas(onde)
            else:
                mostrar_duvidas(onde, partida)
        return
    if pasta.exists() != args.continuar:
        a.error("resultado antigo não se apaga" if pasta.exists() else "não há o que continuar")
    if args.continuar:
        parou = json.loads((pasta / "resumo.json").read_text())["interrompido"]
        if not parou or parou.startswith(NAO_CONTINUA):
            a.error(f"não dá para continuar: {parou or 'esta rodada já terminou'}")
    r = rodar(CerebroClaude(), pasta, partida, args.continuar)
    print(json.dumps({k: r.get(k) for k in ("resultado", "consultas", "interrompido")},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
