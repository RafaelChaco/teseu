"""Quanto um Teseu varia sozinho: cópias iguais, sem troca, vivem a mesma vida nova.

    python3 -m organismo.variacao --nome etapa3_variacao_b --de etapa2_repeticao_b

O Plank salva o Teseu e carrega 3 cópias. Cada uma vive a vida 6 no clima 3037, sabe do fim e faz
1 prova. Uma cópia só começa se a vida inteira couber no limite. Se a rodada cair, `--continuar`
aproveita as cópias completas, que nunca se refazem. A interrompida não conta, mas gastou limite.
"""

import argparse
import json
from itertools import combinations
from pathlib import Path

from mundo.mundo import Mundo
from mundo.prova import MUNDOS
from organismo.cerebro import CerebroClaude, Contador
from organismo.piloto import PROVA, UMA_RODADA, notas, somar_gasto, viver
from organismo.prova_nova import MODELO, ModeloDiferente, restaurar
from organismo.salvos import carregar, comparar, salvar
from organismo.vidas import RESULTADOS, contar_tentativas, criar_anotador
from plank import ler, trocar

SEMENTE = 3037
COPIAS = 3
LIMITE = 700 - 270  # o total aprovado menos a prova nova
UMA_COPIA = 21 * UMA_RODADA + UMA_RODADA + PROVA  # no máximo: 140


def perda_no_diario(teseu) -> bool:
    """O diário curto esquece. A visão ainda tem lá alguma azul no molhado que fez mal?"""
    return any("Chão molhado: sim" in x and "Ação: comer_azul. A energia mudou -" in x
               for x in teseu.diarios["visao"])


def rodar(cerebro, pasta: Path, origem: str, copias=COPIAS, semente=SEMENTE, limite=LIMITE,
          continuar=False, parte_nova=None, provar=None) -> dict:
    """`parte_nova`: troca essa parte antes da vida. `provar`: como fazer a prova depois dela."""
    provar = provar or (lambda teseu, vida, onde: teseu.fazer_prova(onde))
    if continuar:
        r = json.loads((pasta / "resumo.json").read_text())
        consultas = [json.loads(x) for x in (pasta / "conversas.jsonl").read_text().splitlines()]
        r["interrupcoes"].append(r["interrompido"])
        r["interrompido"], semente = "em andamento", r["semente"]
    else:
        pasta.mkdir(parents=True)
        consultas = []
        r = {"origem": origem, "semente": semente, "limite": limite, "interrupcoes": [],
             "parte_nova": parte_nova, "interrompido": "em andamento", "comecadas": 0, "copias": []}
    contador = Contador(r["limite"])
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

    if not continuar:
        original, vivido = restaurar(origem, None, None, None)
        r["mundo"] = vivido["mundo"]
        estado = salvar(original, pasta / "salvo.json", vivido["vidas"][-1]["vida"])
        if parte_nova:
            estado = trocar(estado, parte_nova)
            salvar(carregar(estado, None, None), pasta / "trocado.json",
                   estado["vidas_vividas"], estado["trocas"])
    escrever()
    try:
        while len(r["copias"]) < copias:
            if contador.restantes < UMA_COPIA:
                r["copias_que_nao_couberam"] = copias - len(r["copias"])
                break
            r["comecadas"] += 1
            numero = r["comecadas"]  # uma cópia interrompida deixa o número dela para trás
            escrever()
            estado = ler(pasta / ("trocado.json" if r.get("parte_nova") else "salvo.json"))
            teseu = carregar(estado, cerebro, contador, anotar)
            teseu.semente, vida = semente, estado["vidas_vividas"] + 1
            print(f"--- cópia {numero}", flush=True)
            mundo = Mundo(semente, MUNDOS[r["mundo"]])
            turnos = viver(teseu, mundo, 0, {"copia": numero, "vida": vida})
            teseu.saber_do_fim(mundo.perceber(), mundo.chegou_ao_fim,
                               {"fase": "fim", "copia": numero, "vida": vida})
            salvar(teseu, pasta / f"copia_{numero}.json", vida, estado["trocas"])
            lembra = perda_no_diario(teseu)
            prova = notas(provar(teseu, vida, {"fase": "prova_da_copia", "copia": numero}))
            r["copias"].append({"copia": numero, "turnos_vividos": mundo.turno,
                                "chegou_ao_fim": mundo.chegou_ao_fim, "prova": prova,
                                "perda_da_azul_no_diario": lembra,
                                "tentativas": contar_tentativas([turnos]),
                                "turnos": json.loads(json.dumps(turnos))})
            print(f"cópia {numero}: {mundo.turno} turnos, {prova[r['mundo']]}", flush=True)
            escrever()
        r["pares"] = [{"copias": [a["copia"], b["copia"]], **comparar(a["turnos"], b["turnos"])}
                      for a, b in combinations(r["copias"], 2)]
        r["interrompido"] = None
    except Exception as erro:
        r["interrompido"] = f"{type(erro).__name__}: {str(erro)[:300]}"
    escrever()
    return r


def main() -> None:
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--nome", required=True)
    a.add_argument("--de", required=True)
    a.add_argument("--continuar", action="store_true")
    args = a.parse_args()
    pasta = RESULTADOS / args.nome
    if pasta.exists() != args.continuar:
        a.error("resultado antigo não se apaga" if pasta.exists() else "não há o que continuar")
    if args.continuar and not json.loads((pasta / "resumo.json").read_text())["interrompido"]:
        a.error("esta rodada já terminou")
    r = rodar(CerebroClaude(), pasta, args.de, continuar=args.continuar)
    print(json.dumps({k: r.get(k) for k in ("pares", "consultas", "interrompido")},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
