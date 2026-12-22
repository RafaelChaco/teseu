"""O piloto da etapa 2: prova, uma vida no mundo invertido, aviso do fim e prova de novo.

    python3 -m organismo.piloto --nome etapa2_piloto

Para em qualquer um destes casos: limite de consultas, créditos pagos ou erro repetido.
O que já aconteceu fica guardado.
"""

import argparse
import json
import threading
from pathlib import Path

from mundo.mundo import Mundo
from mundo.prova import MUNDOS, corrigir
from mundo.regras import Regras, Situacao
from organismo.cerebro import CerebroClaude, Contador
from organismo.partes import ORDEM, instrucoes
from organismo.teseu import Teseu

LIMITE = 169  # 170 aprovadas, menos 1 usada no teste de conexão
SEMENTE = 3001
PROVA, UMA_RODADA = 30, 5
# Um turno novo só começa se sobrar o bastante para ele e para a segunda prova.
RESERVA = PROVA + UMA_RODADA


def olhar_regras(regras: Regras, mundo: Mundo, p, acao: str) -> dict:
    """Para cada regra em jogo neste turno: a ação era boa ou ruim, e ele fez ou evitou?"""
    s = Situacao(p.periodo, p.chao_molhado, mundo.ultima_fruta)
    visto = {}
    for fruta in ("azul", "vermelha"):
        if fruta in p.frutas:
            visto[fruta] = {"boa": not regras.fruta_faz_mal(fruta, s),
                            "fez": acao == f"comer_{fruta}"}
    visto["agua"] = {"boa": not regras.agua_consome(s), "fez": acao in ("beber", "dormir_rio")}
    return visto


def viver(teseu: Teseu, mundo: Mundo, reserva: int = RESERVA, onde: dict | None = None
          ) -> list[dict]:
    turnos = []
    while not mundo.acabou and teseu.contador.restantes >= reserva:
        p, turno, ultima_fruta = mundo.perceber(), mundo.turno, mundo.ultima_fruta
        decisao = teseu.decidir(p, {"fase": "vida", **(onde or {}), "turno": turno})
        regras = olhar_regras(mundo.regras, mundo, p, decisao["acao"])
        mundo.agir(decisao["acao"])
        if teseu.com_diario:
            teseu.escrever_diario(onde["vida"], p, decisao, mundo.ultima_variacao)
        turnos.append({"turno": turno, "dia": p.dia, "periodo": p.periodo,
                       "chao_molhado": p.chao_molhado, "frutas": p.frutas,
                       "ultima_fruta": ultima_fruta, "sede": p.sede,
                       "energia_antes": p.energia, "acao": decisao["acao"],
                       "variacao": mundo.ultima_variacao, "energia_depois": mundo.energia,
                       "quem_decidiu": decisao["quem_decidiu"], "regras": regras})
        print(f"turno {turno:2} {p.periodo:6} energia {p.energia:3} -> {decisao['acao']:15}"
              f"{mundo.ultima_variacao:+4} = {mundo.energia:3}   ({teseu.contador.usadas} consultas)",
              flush=True)
    return turnos


def notas(respostas: list[str]) -> dict:
    return {"respostas": respostas, **{m: corrigir(respostas, r) for m, r in MUNDOS.items()}}


def rodar(cerebro, pasta: Path, nome_do_mundo="invertido", semente=SEMENTE, limite=LIMITE) -> dict:
    pasta.mkdir(parents=True)
    trava, consultas = threading.Lock(), []

    def anotar(registro):
        with trava, open(pasta / "conversas.jsonl", "a") as arquivo:
            arquivo.write(json.dumps(registro, ensure_ascii=False) + "\n")
            consultas.append(registro)

    def guardar_memorias(momento):
        for parte in ORDEM:
            arquivo = pasta / "memorias" / momento / f"{parte}.md"
            arquivo.parent.mkdir(parents=True, exist_ok=True)
            arquivo.write_text(teseu.memorias[parte] + "\n")

    (pasta / "instrucoes.json").write_text(
        json.dumps({n: instrucoes(n) for n in ORDEM}, ensure_ascii=False, indent=2) + "\n")
    teseu = Teseu(cerebro, Contador(limite), semente, anotar)
    mundo = Mundo(semente, MUNDOS[nome_do_mundo])
    r = {"mundo": nome_do_mundo, "semente": semente, "limite": limite, "interrompido": None}
    try:
        r["prova_antes"] = notas(teseu.fazer_prova({"fase": "prova_antes"}))
        print("prova antes:", r["prova_antes"], flush=True)
        r["vida"] = viver(teseu, mundo)
        r["chegou_ao_fim"], r["turnos_vividos"] = mundo.chegou_ao_fim, mundo.turno
        r["soube_do_fim"] = mundo.acabou and teseu.contador.restantes >= RESERVA
        if r["soube_do_fim"]:
            teseu.saber_do_fim(mundo.perceber(), mundo.chegou_ao_fim, {"fase": "fim"})
        guardar_memorias("depois_da_vida")
        r["prova_depois"] = notas(teseu.fazer_prova({"fase": "prova_depois"}))
        print("prova depois:", r["prova_depois"], flush=True)
    except Exception as erro:
        r["interrompido"] = f"{type(erro).__name__}: {str(erro)[:300]}"
        guardar_memorias("na_interrupcao")
    r["consultas"] = teseu.contador.usadas
    r["gasto"] = somar_gasto(consultas)
    (pasta / "resumo.json").write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n")
    return r


def somar_gasto(consultas: list[dict]) -> dict:
    boas = [c for c in consultas if "saida" in c]
    avisos = [c["limite_do_plano"] for c in boas if c.get("limite_do_plano")]
    return {"com_resposta": len(boas), "com_erro": len(consultas) - len(boas),
            **{k: round(sum(c.get(k, 0) for c in boas), 4) for k in (
                "tokens_entrada", "tokens_saida", "custo_equivalente_usd", "segundos")},
            "limite_do_plano_no_inicio": avisos[0] if avisos else None,
            "limite_do_plano_no_fim": avisos[-1] if avisos else None}


def main() -> None:
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--nome", required=True)
    args = a.parse_args()
    pasta = Path(__file__).parent.parent / "resultados" / args.nome
    if pasta.exists():
        a.error(f"{args.nome} já existe. Resultado antigo não se apaga: use outro nome.")
    r = rodar(CerebroClaude(), pasta)
    print(json.dumps({k: r.get(k) for k in ("chegou_ao_fim", "turnos_vividos", "consultas",
                                           "interrompido", "gasto")}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
