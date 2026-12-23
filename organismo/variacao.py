"""Quanto um Teseu varia sozinho: cópias iguais, sem troca, vivem a mesma vida nova.

    python3 -m organismo.variacao --nome etapa3_variacao_b --de etapa2_repeticao_b

O Plank salva o Teseu e carrega 3 cópias. Cada uma vive a vida 6 no clima 3037, sabe do fim e faz
1 prova. Uma cópia só começa se a vida inteira couber no limite. Cópia interrompida não conta.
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
from organismo.vidas import RESULTADOS, contar_tentativas, criar_anotador
from plank import carregar, comparar, salvar
from plank.plank import ler

SEMENTE = 3037
COPIAS = 3
LIMITE = 700 - 270  # o total aprovado menos a prova nova
UMA_COPIA = 21 * UMA_RODADA + UMA_RODADA + PROVA  # no máximo: 140


def rodar(cerebro, pasta: Path, origem: str, copias=COPIAS, semente=SEMENTE, limite=LIMITE) -> dict:
    pasta.mkdir(parents=True)
    consultas, contador = [], Contador(limite)
    guardar = criar_anotador(pasta, contador, consultas)
    r = {"origem": origem, "semente": semente, "limite": limite, "interrompido": "em andamento",
         "copias": []}

    def anotar(registro):
        guardar(registro)
        if "saida" in registro and registro.get("modelo") != MODELO:
            erro = ModeloDiferente(str(registro.get("modelo")))
            contador.fechar(erro)
            raise erro

    def escrever():
        r["consultas"], r["gasto"] = contador.usadas, somar_gasto(consultas)
        (pasta / "resumo.json").write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n")

    original, vivido = restaurar(origem, None, None, None)
    r["mundo"] = vivido["mundo"]
    salvar(original, pasta / "salvo.json", vivido["vidas"][-1]["vida"])
    escrever()
    try:
        for numero in range(1, copias + 1):
            if contador.restantes < UMA_COPIA:
                r["copias_que_nao_couberam"] = copias - numero + 1
                break
            estado = ler(pasta / "salvo.json")
            teseu = carregar(estado, cerebro, contador, anotar)
            teseu.semente, vida = semente, estado["vidas_vividas"] + 1
            print(f"--- cópia {numero}", flush=True)
            mundo = Mundo(semente, MUNDOS[r["mundo"]])
            turnos = viver(teseu, mundo, 0, {"copia": numero, "vida": vida})
            teseu.saber_do_fim(mundo.perceber(), mundo.chegou_ao_fim,
                               {"fase": "fim", "copia": numero, "vida": vida})
            salvar(teseu, pasta / f"copia_{numero}.json", vida)
            prova = notas(teseu.fazer_prova({"fase": "prova_da_copia", "copia": numero}))
            r["copias"].append({"copia": numero, "turnos_vividos": mundo.turno,
                                "chegou_ao_fim": mundo.chegou_ao_fim, "prova": prova,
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
    args = a.parse_args()
    pasta = RESULTADOS / args.nome
    if pasta.exists():
        a.error(f"{args.nome} já existe. Resultado antigo não se apaga: use outro nome.")
    r = rodar(CerebroClaude(), pasta, args.de)
    print(json.dumps({k: r.get(k) for k in ("pares", "consultas", "interrompido")},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
