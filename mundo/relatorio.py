"""Roda as vidas e a prova, e compara o resultado com o critério do ROADMAP.

    python3 -m mundo.relatorio --sementes 1-1000 --nome rodada3
"""

import argparse
import json
from dataclasses import asdict
from multiprocessing import Pool
from pathlib import Path
from statistics import mean

from mundo.jogadores import (ATALHOS, DO_CETICO, FIXAS, HABITOS, PRINCIPAIS, SEM_UMA_REGRA,
                             Sabio, SabioQueErra)
from mundo.mundo import Config, Mundo
from mundo.prova import ELEMENTOS, INVERTIDO, MUNDOS, PERGUNTAS, aplicar, corrigir
from mundo.regras import Regras

MINIMO_SABIO = 0.80
MAXIMO_OUTROS = 0.20

GRUPOS = {"principais": PRINCIPAIS, "fixas": FIXAS, "habitos": HABITOS, "do_cetico": DO_CETICO,
          "sem_uma_regra": SEM_UMA_REGRA}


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


def medir_um_erro(sementes, config=Config()) -> dict:
    """O que acontece com um sábio que come uma fruta ruim uma única vez?"""
    erros = mortes_na_hora = chegaram = 0
    for semente in sementes:
        mundo, jogador = Mundo(semente, Regras(), config), SabioQueErra(semente)
        while not mundo.acabou:
            ja_tinha_errado = jogador.errou
            mundo.agir(jogador.decidir(mundo.perceber()))
            if jogador.errou and not ja_tinha_errado:
                erros += 1
                mortes_na_hora += not mundo.vivo
        chegaram += jogador.errou and mundo.chegou_ao_fim
    return {"vidas_com_um_erro": erros, "morreram_na_hora": mortes_na_hora,
            "chegaram_ao_fim": chegaram}


def _medir_um(pedido):
    grupo, nome, *resto = pedido
    return medir(GRUPOS[grupo][nome], *resto)


def sabio_invertido(semente):
    return Sabio(semente, INVERTIDO)


def rodar_prova(semente: int) -> dict:
    """Acertos (0 a 2 por regra) de cada sábio e de cada atalho, nos dois mundos."""
    jogadores = {"sabio do mundo normal": Sabio, "sabio do mundo invertido": sabio_invertido,
                 **{nome: criar for nome, (criar, _) in ATALHOS.items()}}
    notas = {}
    for nome, criar in jogadores.items():
        respostas = aplicar(criar, semente)
        notas[nome] = {m: corrigir(respostas, regras) for m, regras in MUNDOS.items()}
    return notas


def gerar(sementes, config=Config()) -> dict:
    r = {"sementes": [sementes[0], sementes[-1]], "regras": asdict(Regras()),
         "regras_invertidas": asdict(INVERTIDO), "config": asdict(config),
         "criterio": {"sabio_minimo": MINIMO_SABIO, "outros_maximo": MAXIMO_OUTROS}}
    # Cada jogador é medido em um processo separado, só para terminar mais rápido.
    pedidos = [(g, nome, sementes, Regras(), config) for g in GRUPOS for nome in GRUPOS[g]]
    with Pool() as processos:
        medidas = processos.map(_medir_um, pedidos, chunksize=2)
    for (grupo, nome, *_), medida in zip(pedidos, medidas):
        r.setdefault(grupo, {})[nome] = medida
    r["sabio_no_mundo_invertido"] = medir(sabio_invertido, sementes, INVERTIDO, config)

    r["um_erro_de_fruta"] = medir_um_erro(sementes, config)

    r["prova"] = rodar_prova(sementes[0])
    # O acaso pode acertar por sorte, então a prova dele é repetida.
    totais = [sum(corrigir(aplicar(PRINCIPAIS["acaso"], s), MUNDOS["normal"]).values())
              for s in sementes]
    r["prova_do_acaso"] = {"provas": len(totais), "acertos_em_media": round(mean(totais), 2),
                           "acertaram_tudo": sum(t == len(PERGUNTAS) for t in totais)}
    r["falhas"] = falhas_de_vida(r["principais"]) + falhas_da_prova(r["prova"])
    r["pronto"] = not r["falhas"]
    return r


def falhas_de_vida(principais: dict) -> list[str]:
    ruins = []
    for nome, m in principais.items():
        taxa = m["chegaram_ao_fim"] / m["vidas"]
        if nome == "sabio" and taxa < MINIMO_SABIO:
            ruins.append(f"{nome}: chegou ao fim em menos de {MINIMO_SABIO:.0%}")
        if nome != "sabio" and taxa > MAXIMO_OUTROS:
            ruins.append(f"{nome}: chegou ao fim em mais de {MAXIMO_OUTROS:.0%}")
    return ruins


def falhas_da_prova(notas: dict) -> list[str]:
    """O sábio de cada mundo tem que acertar tudo, e cada atalho tem que errar o que ignora."""
    ruins = []
    for mundo in MUNDOS:
        nome = f"sabio do mundo {mundo}"
        if any(notas[nome][mundo][e] < 2 for e in ELEMENTOS):
            ruins.append(f"{nome}: errou na prova")
    for nome, (_, ignora) in ATALHOS.items():
        for regra, tipo in ignora.items():
            # O cego erra nos dois mundos; o hábito, pelo menos no invertido.
            for mundo in MUNDOS if tipo == "cego" else ("invertido",):
                if notas[nome][mundo][regra] == 2:
                    ruins.append(f"{nome}: acertou tudo de {regra} no mundo {mundo}")
    return ruins


def mostrar(r: dict) -> None:
    titulos = {"principais": "Vidas: os quatro jogadores",
               "fixas": "Vidas: as 3 melhores fixas (fora do critério)",
               "habitos": "Vidas: os 3 melhores hábitos (fora do critério)",
               "do_cetico": "Vidas: atalhos da segunda auditoria (fora do critério)",
               "sem_uma_regra": "Vidas: sábio sem uma regra (fora do critério)"}

    def linha(nome, m):
        conta = f"{m['chegaram_ao_fim']}/{m['vidas']} ({m['chegaram_ao_fim'] / m['vidas']:.1%})"
        print(f"{nome:52}{conta:>18}{m['turnos_em_media']:>18}")

    print(f"Sementes {r['sementes'][0]} a {r['sementes'][1]}")
    for grupo, titulo in titulos.items():
        print(f"\n{titulo}\n{'':52}{'chegaram ao fim':>18}{'turnos em média':>18}")
        linhas = list(r[grupo].items())
        if grupo in ("fixas", "habitos"):
            linhas = sorted(linhas, key=lambda x: -x[1]["chegaram_ao_fim"])[:3]
        for nome, m in linhas:
            linha(nome, m)
    print("\nVidas no mundo invertido (fora do critério)")
    linha("sabio do mundo invertido", r["sabio_no_mundo_invertido"])

    e = r["um_erro_de_fruta"]
    print(f"\nSábio que come uma fruta ruim uma única vez (fora do critério)\n"
          f"{e['vidas_com_um_erro']} vidas: {e['morreram_na_hora']} morreram na hora, "
          f"{e['chegaram_ao_fim']} chegaram ao fim")

    print("\nProva: acertos de azul, vermelha e água (2 de cada)")
    print(f"{'':52}{'normal':>14}{'invertido':>14}")
    for nome, notas in r["prova"].items():
        if nome not in FIXAS and nome not in HABITOS:
            print(f"{nome:52}" + "".join(
                f"{' '.join(str(notas[m][e]) for e in ELEMENTOS):>14}" for m in MUNDOS))
    print(f"(as {len(FIXAS)} fixas e os {len(HABITOS)} hábitos estão no arquivo)")
    a = r["prova_do_acaso"]
    print(f"Acaso: {a['acertos_em_media']} de {len(PERGUNTAS)} em média; "
          f"acertou tudo em {a['acertaram_tudo']} de {a['provas']} provas")

    print("\nPRONTO: critério cumprido" if r["pronto"]
          else "\nNÃO PRONTO:\n- " + "\n- ".join(r["falhas"]))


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
