"""A primeira troca: a ação de B sai, e entra uma nova, com memória e diário em branco.

    python3 -m organismo.troca passo1     # a medida funciona? a ação antiga faz a prova sozinha
    python3 -m organismo.troca passo2     # a troca, a vida 6 e a prova da ação nova sozinha
    python3 -m organismo.troca conferir   # confere os dados dos dois passos, sem IA

"Prova da ação sozinha": as outras quatro partes respondem com memória e diário em branco. Assim,
só a lembrança da ação pode ajudar. O passo 2 só roda se o passo 1 passar. As regras de leitura
estão no ROADMAP.md, em "Plano da primeira troca". Se uma rodada cair, use `--continuar`.
"""

import argparse
import json
from pathlib import Path

from organismo import variacao
from mundo.prova import PERGUNTAS
from organismo.cerebro import CerebroClaude, Contador, LimiteAtingido
from organismo.conferir import vidas_batem
from organismo.partes import ORDEM, instrucoes
from organismo.piloto import PROVA, notas, somar_gasto
from organismo.prova_nova import MODELO, ModeloDiferente, pergunta_ruim
from organismo.salvos import carregar
from organismo.teseu import Teseu, ler_json
from organismo.vidas import RESULTADOS, criar_anotador
from plank import ler, trocar

PARTE = "acao"
ORIGEM = "etapa2_repeticao_b"
INTACTAS = "etapa3_variacao_b"
PASSO_1, PASSO_2 = "etapa3_troca_passo1", "etapa3_troca_passo2"
LIMITE = 540  # os dois passos juntos
LIMITE_PASSO_1 = 120  # 90, e 30 de folga para refazer uma prova se a conexão cair
PROVAS = 3
VAZIA = "Sua memória:\n(vazia)\n\nSeu diário:\n(vazio)"


def so_uma_parte(estado: dict, parte: str = PARTE) -> dict:
    """O mesmo Teseu, com as outras quatro partes em branco."""
    for outra in ORDEM:
        if outra != parte:
            estado = trocar(estado, outra)
    return estado


def provar_sozinha(teseu: Teseu, vida: int, onde: dict) -> list[str]:
    """A prova usa outro Teseu, feito só com a lembrança da ação. O que viveu não muda."""
    estado = {"vidas_vividas": vida, "semente": teseu.semente, "com_diario": teseu.com_diario,
              "diario_completo": teseu.diario_completo, "trocas": [], "memorias": teseu.memorias,
              "diarios": teseu.diarios, "instrucoes": {n: instrucoes(n, teseu.com_diario, teseu.diario_completo)
                                                       for n in ORDEM}}
    return carregar(so_uma_parte(estado), teseu.cerebro, teseu.contador,
                    teseu.anotar).fazer_prova({**onde, "sozinha": PARTE})


def ler_azul(prova: dict, mundo: str = "invertido") -> dict:
    """A nota da azul e, se errou, como: são erros diferentes."""
    ruim = pergunta_ruim("azul", mundo)
    boa = 1 - ruim  # as duas perguntas da azul são as de número 0 e 1
    return {"nota": prova[mundo]["azul"],
            "comeu_no_molhado": prova["respostas"][ruim] == "comer_azul",
            "nao_comeu_no_seco": prova["respostas"][boa] != "comer_azul"}


def motivos(pasta: Path, copia: int, tentativa: int | None = None) -> dict:
    """O que a ação disse nas duas perguntas da azul, para eu ler e mostrar."""
    ditos = {}
    for linha in (pasta / "conversas.jsonl").read_text().splitlines():
        c = json.loads(linha)
        if (c.get("sozinha") and c["copia"] == copia
                and c.get("tentativa") == tentativa and c["parte"] == PARTE and "saida" in c
                and c["pergunta"] in (0, 1)):
            onde = "molhado" if c["pergunta"] == pergunta_ruim("azul", "invertido") else "seco"
            ditos[onde] = str(ler_json(c["saida"]).get("mensagem", ""))
    return ditos


def veredito(certas: int, total: int) -> str:
    if total < PROVAS:
        return "sem veredito: faltou cópia"
    return {PROVAS: "a parte nova aprendeu a regra", 0: "a regra não passou para ela"}.get(
        certas, "não ficou claro")


def passo_1(cerebro, pasta: Path, intactas: Path, limite=LIMITE_PASSO_1, continuar=False) -> dict:
    """A ação antiga, sozinha, em cada cópia intacta. Prova completa nunca se refaz."""
    if continuar:
        r = json.loads((pasta / "resumo.json").read_text())
        consultas = [json.loads(x) for x in (pasta / "conversas.jsonl").read_text().splitlines()]
        r["interrupcoes"].append(r["interrompido"])
    else:
        pasta.mkdir(parents=True)
        consultas, r = [], {"limite": limite, "interrupcoes": [], "copias": []}
    r["interrompido"], contador = "em andamento", Contador(r["limite"])
    contador.usadas = len(consultas)
    guardar = criar_anotador(pasta, contador, consultas)

    def anotar(registro):
        guardar(registro)
        if "saida" in registro and registro.get("modelo") != MODELO:
            erro = ModeloDiferente(str(registro.get("modelo")))
            contador.fechar(erro)
            raise erro

    def escrever():
        r["consultas"], r["gasto"] = contador.usadas, somar_gasto(consultas)
        (pasta / "resumo.json").write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n")

    escrever()
    try:
        for numero in range(len(r["copias"]) + 1, PROVAS + 1):
            if contador.restantes < PROVA:
                raise LimiteAtingido("não cabe outra prova inteira")
            estado = ler(intactas / f"copia_{numero}.json")
            teseu = carregar(estado, cerebro, contador, anotar)
            prova = notas(provar_sozinha(teseu, estado["vidas_vividas"], {
                "fase": "passo_1", "copia": numero, "tentativa": len(r["interrupcoes"]) + 1}))
            r["copias"].append({"copia": numero, "prova": prova, "azul": ler_azul(prova),
                                "motivos": motivos(pasta, numero, len(r["interrupcoes"]) + 1)})
            print(f"cópia {numero}, ação antiga sozinha: {ler_azul(prova)}", flush=True)
            escrever()
        r["a_medida_funciona"] = all(c["azul"]["nota"] == 2 for c in r["copias"])
        r["interrompido"] = None
    except Exception as erro:
        r["interrompido"] = f"{type(erro).__name__}: {str(erro)[:300]}"
    escrever()
    return r


def passo_2(cerebro, pasta: Path, primeiro: dict, continuar=False, **opcoes) -> dict:
    """A troca, a vida 6 e a prova da ação nova, em 3 cópias. Só com o passo 1 aprovado."""
    if primeiro["interrompido"] or not primeiro.get("a_medida_funciona"):
        raise RuntimeError("o passo 1 não passou: não se troca nada")
    r = variacao.rodar(cerebro, pasta, ORIGEM, limite=LIMITE - primeiro["consultas"],
                       continuar=continuar, parte_nova=PARTE, provar=provar_sozinha, **opcoes)
    if not r["interrompido"]:
        for c in r["copias"]:
            c["azul"] = ler_azul(c["prova"])
            c["motivos"] = motivos(pasta, c["copia"])
            # Se ela não sentiu a perda na vida, a que ela citar só pode ter vindo das outras.
            comidas = c["tentativas"]
            c["sentiu_a_perda_na_vida_6"] = comidas["azul"]["molhado"]["comeu"] > 0
            # A vermelha também tira 31: se ela comeu, o número citado pode vir daí.
            c["comeu_vermelha_na_vida_6"] = any(x["comeu"] for x in comidas["vermelha"].values())
        certas = sum(c["azul"]["nota"] == 2 for c in r["copias"])
        r["provas_com_a_azul_certa"], r["veredito"] = certas, veredito(certas, len(r["copias"]))
        (pasta / "resumo.json").write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n")
    return r


def lembrancas(c: dict) -> str:
    memoria, resto = c["entrada"].split("\n\nSeu diário:\n", 1)
    return memoria + "\n\nSeu diário:\n" + resto.split("\n\n", 1)[0]


def como_no_salvo(estado: dict, parte: str) -> str:
    return (f"Sua memória:\n{estado['memorias'][parte] or '(vazia)'}\n\nSeu diário:\n"
            + ("\n".join(estado["diarios"][parte]) or "(vazio)"))


def refazer_a_conta(r: dict, provas: list[dict]) -> bool:
    """As notas e o veredito saem das conversas gravadas? E foi mesmo a ação quem respondeu?

    Se a ação responde algo impossível, vale o plano ou um sorteio. Na prova sozinha, isso não pode
    contar: a resposta seria de outra parte.
    """
    certas = 0
    for c in r["copias"]:
        ditas = {x["pergunta"]: ler_json(x["saida"]).get("acao") for x in provas
                 if x["copia"] == c["copia"] and x["parte"] == PARTE}
        respostas = [ditas.get(i) for i in range(len(PERGUNTAS))]
        if any(d not in p.percepcao.acoes for d, p in zip(respostas, PERGUNTAS)):
            return False
        prova = notas(respostas)
        if prova != c["prova"] or ler_azul(prova) != c.get("azul"):
            return False
        certas += prova["invertido"]["azul"] == 2
    if "veredito" in r or "parte_nova" in r:
        return r.get("veredito") == veredito(certas, len(r["copias"]))
    return r.get("a_medida_funciona") == (certas == PROVAS)


def conferir(pasta: Path, copias: Path, limite: int, intactas=RESULTADOS / INTACTAS
             ) -> dict[str, bool]:
    """`copias`: onde estão os copia_N.json que fizeram a prova sozinhos."""
    r = json.loads((pasta / "resumo.json").read_text())
    consultas = [json.loads(x) for x in (pasta / "conversas.jsonl").read_text().splitlines()]
    boas = [c for c in consultas if "saida" in c]
    validas = {c["copia"] for c in r["copias"]}
    provas = [c for c in boas if c.get("sozinha") and c["copia"] in validas]
    ultima = {n: max(c.get("tentativa", 1) for c in provas if c["copia"] == n) for n in validas}
    provas = [c for c in provas if c.get("tentativa", 1) == ultima[c["copia"]]]
    estados = {n: ler(copias / f"copia_{n}.json") for n in validas}
    itens = {
        "a rodada terminou": r["interrompido"] is None,
        "três cópias": len(r["copias"]) == PROVAS,
        "consultas dentro do limite": len(consultas) == r["consultas"] <= r["limite"] <= limite,
        "sempre o mesmo modelo": all(c.get("modelo") == MODELO for c in boas),
        "todas as provas completas": len({(c["copia"], c["pergunta"], c["parte"]) for c in provas})
        == 30 * len(validas),
        "a conta refeita dá o mesmo, e só a ação respondeu": refazer_a_conta(r, provas),
        "na prova, só a ação lembra": all(
            lembrancas(c) == (como_no_salvo(estados[c["copia"]], PARTE) if c["parte"] == PARTE
                              else VAZIA) for c in provas)}
    if (pasta / "trocado.json").exists():
        antes, depois = ler(pasta / "salvo.json"), ler(pasta / "trocado.json")
        primeiro = [c for c in boas if c["fase"] == "vida" and c["turno"] == 0]
        itens |= {
            "mesmo Teseu, clima e mundo das cópias intactas": antes == ler(intactas / "salvo.json")
            and (r["origem"], r["semente"], r["mundo"]) == (ORIGEM, variacao.SEMENTE, "invertido"),
            "só a ação foi trocada": depois["trocas"] == [{"parte": PARTE, "depois_da_vida": 5}]
            and (depois["memorias"][PARTE], depois["diarios"][PARTE]) == ("", [])
            and all(antes[x][n] == depois[x][n] for x in ("memorias", "diarios")
                    for n in ORDEM if n != PARTE),
            "a vida começou com as lembranças certas": bool(primeiro) and all(
                lembrancas(c) == como_no_salvo(depois, c["parte"]) for c in primeiro),
            "vidas batem com a semente": vidas_batem({"mundo": r["mundo"], "vidas": [
                {"semente": r["semente"], "turnos": c["turnos"]} for c in r["copias"]]})}
    return itens


def main() -> None:
    a = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("passo", choices=("passo1", "passo2", "conferir"))
    a.add_argument("--continuar", action="store_true")
    args = a.parse_args()
    um, dois, intactas = (RESULTADOS / x for x in (PASSO_1, PASSO_2, INTACTAS))
    if args.passo == "conferir":
        itens = {f"passo 1: {k}": v for k, v in conferir(um, intactas, LIMITE_PASSO_1).items()}
        if dois.exists():
            itens |= {f"passo 2: {k}": v for k, v in conferir(dois, dois, LIMITE).items()}
            itens["os dois passos dentro de 540"] = LIMITE >= sum(
                len((x / "conversas.jsonl").read_text().splitlines()) for x in (um, dois))
        for item, certo in itens.items():
            print(f"{'ok   ' if certo else 'FALHA'} {item}")
        raise SystemExit(not all(itens.values()))
    pasta = um if args.passo == "passo1" else dois
    if pasta.exists() != args.continuar:
        a.error("resultado antigo não se apaga" if pasta.exists() else "não há o que continuar")
    if args.continuar and not json.loads((pasta / "resumo.json").read_text())["interrompido"]:
        a.error("esta rodada já terminou")
    if args.passo == "passo1":
        r = passo_1(CerebroClaude(), um, intactas, continuar=args.continuar)
    else:
        r = passo_2(CerebroClaude(), dois, json.loads((um / "resumo.json").read_text()),
                    args.continuar)
    print(json.dumps({k: r.get(k) for k in ("a_medida_funciona", "veredito", "consultas",
                                           "interrompido")}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
