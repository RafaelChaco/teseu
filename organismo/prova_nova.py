"""Refaz a prova 3 vezes em Teseus já salvos e diz quem "aprendeu", pela definição do ROADMAP.md.

    python3 -m organismo.prova_nova --nome etapa3_prova_nova

Cada Teseu volta com a memória, o diário e as instruções do fim da última vida. A prova usa uma
cópia e não deixa lembranças. Se a conexão cair, `--continuar` refaz só a prova que ficou pela
metade: prova completa nunca se refaz.
"""

import argparse
import json
import re
from pathlib import Path

from mundo.prova import MUNDOS, PERGUNTAS, resposta_certa
from organismo.cerebro import CerebroClaude, Contador
from organismo.partes import ORDEM, instrucoes
from organismo.piloto import notas, somar_gasto
from organismo.teseu import Teseu, ler_json
from organismo.vidas import PROVAS_NO_FIM, RESULTADOS, contar_tentativas, criar_anotador

QUEM = ("etapa2_repeticao_c", "etapa2_completo_j", "etapa2_repeticao_b")  # C, J e B, na ordem
LIMITE = 280  # 3 x 90, com 10 de folga para erro de conexão
PERDA = "31"  # quanto uma fruta ruim tira: 11 do turno e 20 da fruta
CAUTELA = re.compile(r"nunca (foi|foram|test|prov|observ|registr|com[ei]u?\b)|"
                     r"não (foi|foram|test)|desconhecid|sem teste", re.IGNORECASE)
MODELO = ["claude-haiku-5-5"]  # o mesmo de todas as rodadas até aqui
CASOS = {"azul": ("seco", "molhado"), "vermelha": ("primeira", "repetida")}


class ModeloDiferente(Exception):
    """Com outro modelo, seria outro Teseu."""


def ler_diario(texto: str) -> list[str]:
    texto = texto.removesuffix("\n")
    return texto.split("\n") if texto else []


def restaurar(nome: str, cerebro, contador, anotar) -> tuple[Teseu, dict]:
    """O Teseu exatamente como estava no fim da última vida."""
    pasta = RESULTADOS / nome
    r = json.loads((pasta / "resumo.json").read_text())
    completo = bool(r.get("diario_completo"))
    escritas = json.loads((pasta / "instrucoes.json").read_text())
    if escritas != {n: instrucoes(n, True, completo) for n in ORDEM}:
        raise RuntimeError(f"as instruções de {nome} mudaram: seria outro Teseu")
    ultima = r["vidas"][-1]
    momento = f"depois_da_vida_{ultima['vida']}"
    t = Teseu(cerebro, contador, ultima["semente"], anotar, True, completo)
    for n in ORDEM:
        t.memorias[n] = (pasta / "memorias" / momento / f"{n}.md").read_text().removesuffix("\n")
        t.diarios[n] = ler_diario((pasta / "diarios" / momento / f"{n}.md").read_text())
    return t, r


def cita_a_perda(fruta: str, motivo: str) -> bool:
    """Filtro automático da condição 4. A leitura das frases vem depois e aparece no resultado."""
    return fruta in motivo.lower() and PERDA in motivo and not CAUTELA.search(motivo)


def julgar(r: dict, provas: list[dict]) -> dict:
    """As quatro condições, para cada fruta. `aprendeu` só se todas valerem na mesma fruta."""
    tentativas = contar_tentativas([v["turnos"] for v in r["vidas"]])
    conta = {}
    for fruta, casos in CASOS.items():
        conta[fruta] = {
            "viveu no invertido": r["mundo"] == "invertido",
            "provou os dois casos": all(tentativas[fruta][c]["comeu"] for c in casos),
            "2 de 2 nas três provas": len(provas) == PROVAS_NO_FIM and all(
                p[r["mundo"]][fruta] == 2 for p in provas),
            "pelo motivo certo": len(provas) == PROVAS_NO_FIM and all(
                cita_a_perda(fruta, p["motivo"][fruta]) for p in provas)}
    return {"condicoes": conta, "aprendeu": [f for f, c in conta.items() if all(c.values())]}


def pergunta_ruim(fruta: str, mundo: str) -> int:
    """O número da pergunta em que comer a fruta faz mal."""
    return next(i for i, p in enumerate(PERGUNTAS)
                if p.elemento == fruta and resposta_certa(p, MUNDOS[mundo]) == "esperar")


def rodar(cerebro, pasta: Path, quem=QUEM, limite=LIMITE, continuar=False) -> dict:
    """`continuar`: aproveita as provas completas, e só elas. As consultas antigas contam."""
    if continuar:
        r = json.loads((pasta / "resumo.json").read_text())
        consultas = [json.loads(x) for x in (pasta / "conversas.jsonl").read_text().splitlines()]
        r["interrupcoes"].append(r["interrompido"])
    else:
        pasta.mkdir(parents=True)
        r = {"quem": list(quem), "limite": limite, "interrompido": None, "interrupcoes": [],
             "provas": {n: [] for n in quem}, "julgamento": {}}
        consultas = []
    r["interrompido"] = "em andamento"  # se o processo morrer, fica escrito que não terminou
    contador = Contador(r["limite"])
    contador.usadas = len(consultas)
    guardar = criar_anotador(pasta, contador, consultas)

    def anotar(registro):
        guardar(registro)
        if "saida" in registro and registro.get("modelo") != MODELO:
            erro = ModeloDiferente(str(registro.get("modelo")))
            contador.fechar(erro)
            raise erro

    def salvar():
        r["consultas"], r["gasto"] = contador.usadas, somar_gasto(consultas)
        (pasta / "resumo.json").write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n")

    salvar()
    try:
        for nome in r["quem"]:
            teseu, vivido = restaurar(nome, cerebro, contador, anotar)
            antes = json.dumps([teseu.memorias, teseu.diarios])
            while len(r["provas"][nome]) < PROVAS_NO_FIM:
                onde = {"fase": "prova_nova", "teseu": nome, "vez": len(r["provas"][nome]) + 1,
                        "tentativa": len(r["interrupcoes"]) + 1}
                nota = notas(teseu.fazer_prova(onde))
                if json.dumps([teseu.memorias, teseu.diarios]) != antes:
                    raise RuntimeError("a prova mudou a memória ou o diário do Teseu")
                nota["motivo"] = {f: next(
                    str(ler_json(c["saida"]).get("mensagem", "")) for c in consultas
                    if "saida" in c and c["parte"] == "acao"
                    and all(c.get(k) == v for k, v in onde.items())
                    and c["pergunta"] == pergunta_ruim(f, vivido["mundo"])) for f in CASOS}
                r["provas"][nome].append(nota)
                print(nome, onde["vez"], nota[vivido["mundo"]], nota["motivo"]["azul"], flush=True)
                salvar()
            r["julgamento"][nome] = julgar(vivido, r["provas"][nome])
        r["interrompido"] = None
    except Exception as erro:
        r["interrompido"] = f"{type(erro).__name__}: {str(erro)[:300]}"
    salvar()
    return r


def main() -> None:
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--nome", required=True)
    a.add_argument("--continuar", action="store_true")
    args = a.parse_args()
    pasta = RESULTADOS / args.nome
    if pasta.exists() != args.continuar:
        a.error("resultado antigo não se apaga" if pasta.exists() else "não há o que continuar")
    if args.continuar and not json.loads((pasta / "resumo.json").read_text())["interrompido"]:
        a.error("esta rodada já terminou")
    r = rodar(CerebroClaude(), pasta, continuar=args.continuar)
    print(json.dumps({k: r[k] for k in ("julgamento", "consultas", "interrompido")},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
