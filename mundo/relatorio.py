"""Roda muitas vidas de cada jogador e compara o resultado com o critério do ROADMAP.

    python3 -m mundo.relatorio --sementes 1-1000 --nome rodada1
"""

import argparse
import json
from dataclasses import asdict
from pathlib import Path
from statistics import mean

from mundo.jogadores import FIXAS, PRINCIPAIS, SEM_UMA_REGRA
from mundo.mundo import Config, Mundo
from mundo.regras import Regras

MINIMO_SABIO = 0.80
MAXIMO_OUTROS = 0.20


def viver(criar_jogador, semente, regras=Regras(), config=Config()) -> Mundo:
    """Roda uma vida inteira e devolve o mundo no estado final."""
    mundo, jogador = Mundo(semente, regras, config), criar_jogador(semente)
    while not mundo.acabou:
        mundo.agir(jogador.decidir(mundo.perceber()))
    return mundo


def medir(criar_jogador, sementes, regras=Regras(), config=Config()) -> dict:
    vidas = [viver(criar_jogador, s, regras, config) for s in sementes]
    return {"vidas": len(vidas),
            "chegaram_ao_fim": sum(v.chegou_ao_fim for v in vidas),
            "turnos_em_media": round(mean(v.turno for v in vidas), 1)}


def gerar(sementes, regras=Regras(), config=Config()) -> dict:
    grupos = {"principais": PRINCIPAIS, "fixas": FIXAS, "sem_uma_regra": SEM_UMA_REGRA}
    r = {"sementes": [sementes[0], sementes[-1]], "regras": asdict(regras),
         "config": asdict(config), "criterio": {"sabio_minimo": MINIMO_SABIO,
                                                "outros_maximo": MAXIMO_OUTROS}}
    for grupo, jogadores in grupos.items():
        r[grupo] = {nome: medir(j, sementes, regras, config) for nome, j in jogadores.items()}
    r["falhas"] = falhas(r)
    r["pronto"] = not r["falhas"]
    return r


def falhas(r: dict) -> list[str]:
    """Quem não cumpriu o critério. A lista vazia quer dizer que tudo passou."""
    ruins = []
    for nome, m in {**r["principais"], **r["fixas"]}.items():
        taxa = m["chegaram_ao_fim"] / m["vidas"]
        passou = taxa >= MINIMO_SABIO if nome == "sabio" else taxa <= MAXIMO_OUTROS
        if not passou:
            ruins.append(nome)
    return ruins


def mostrar(r: dict) -> None:
    titulos = {"principais": "Os quatro jogadores", "fixas": "As 14 estratégias fixas",
               "sem_uma_regra": "Medida extra: sábio sem uma regra (fora do critério)"}
    print(f"Sementes {r['sementes'][0]} a {r['sementes'][1]}")
    for grupo, titulo in titulos.items():
        print(f"\n{titulo}\n{'':34}{'chegaram ao fim':>18}{'turnos em média':>18}")
        for nome, m in r[grupo].items():
            conta = f"{m['chegaram_ao_fim']}/{m['vidas']} ({m['chegaram_ao_fim'] / m['vidas']:.1%})"
            aviso = "  <- fora do critério" if nome in r["falhas"] else ""
            print(f"{nome:34}{conta:>18}{m['turnos_em_media']:>18}{aviso}")
    print("\nPRONTO: critério cumprido" if r["pronto"]
          else f"\nNÃO PRONTO: {', '.join(r['falhas'])}")


def main() -> None:
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--sementes", default="1-1000", help="intervalo, por exemplo 1-1000")
    a.add_argument("--nome", required=True, help="nome do arquivo em resultados/")
    args = a.parse_args()
    inicio, fim = map(int, args.sementes.split("-"))
    arquivo = Path(__file__).parent.parent / "resultados" / f"{args.nome}.json"
    if arquivo.exists():
        a.error(f"{arquivo.name} já existe. Resultado antigo não se apaga: use outro nome.")
    r = gerar(range(inicio, fim + 1))
    mostrar(r)
    arquivo.parent.mkdir(exist_ok=True)
    arquivo.write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n")
    print(f"\nGuardado em resultados/{arquivo.name}")


if __name__ == "__main__":
    main()
