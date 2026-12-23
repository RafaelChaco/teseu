"""Teste das várias vidas, com prova antes e depois.

    python3 -m organismo.vidas --nome etapa2_cinco_vidas          # o Teseu do piloto, sem diário
    python3 -m organismo.vidas --nome etapa2_diario --diario      # um Teseu novo, com diário
    python3 -m organismo.vidas --nome outro --diario --sementes 3007-3011   # em outros climas
    ... --diario --mundo normal    # no mundo normal
    ... --diario --embaralhar      # mensagens do planejamento e da crítica embaralhadas
    ... --diario --completo        # diário com todas as ações, em vez das últimas 21

Ordem: provas de um Teseu sem memória, as 5 vidas e 3 provas do Teseu que viveu. As provas
usam uma cópia das memórias, e o programa confere cada vez que nada mudou.

- Sem diário: 2 provas antes (com a do piloto, são 3) e as vidas 2 a 6. No máximo, 700 consultas.
- Com diário: 3 provas antes, porque as instruções mudaram um pouco, e as vidas 1 a 5. Se ele
  viver quase tudo, passaria de 700. Então a última vida é cortada, para as provas caberem.
- Embaralhado: sem prova antes, porque ainda não há mensagem antiga para embaralhar. No fim, 3
  provas embaralhadas e 3 limpas, com as mensagens verdadeiras.
"""

import argparse
import json
import threading
from pathlib import Path

from mundo.mundo import Mundo
from mundo.prova import MUNDOS
from organismo.cerebro import CerebroClaude, Contador
from organismo.embaralhar import TeseuEmbaralhado
from organismo.partes import ORDEM, instrucoes
from organismo.piloto import PROVA, UMA_RODADA, notas, somar_gasto, viver
from organismo.teseu import Teseu

RESULTADOS = Path(__file__).parent.parent / "resultados"
PILOTO = RESULTADOS / "etapa2_piloto"
LIMITE = 700
SEMENTES = (3002, 3003, 3004, 3005, 3006)  # o clima de cada vida
# O Teseu sem diário viveu as vidas 1 a 5 nestes climas. Repetir permite comparar vida a vida.
SEMENTES_DO_DIARIO = (3001, 3002, 3003, 3004, 3005)
PROVAS_NO_FIM = 3
# Um turno só começa se depois dele ainda couberem o aviso do fim e as provas do fim.
RESERVA = UMA_RODADA + UMA_RODADA + PROVAS_NO_FIM * PROVA
# Uso do plano em que o teste para sozinho. O Rafael pediu para parar se a semana passar de 35%.
APERTADO = {"five_hour": 0.80, "seven_day": 0.35}


class PlanoApertado(Exception):
    """O uso do plano chegou perto do limite. O teste para, e o que já saiu fica guardado."""


def conferir_plano(aviso: dict | None, apertado: dict = APERTADO) -> None:
    for janela, maximo in apertado.items():
        uso = ((aviso or {}).get("unifiedWindows") or {}).get(janela, {}).get("utilization") or 0
        if uso > maximo:
            raise PlanoApertado(f"{janela} em {uso:.0%}")


def ler_memorias(pasta: Path) -> dict[str, str]:
    return {parte: (pasta / f"{parte}.md").read_text().removesuffix("\n") for parte in ORDEM}


def contar_tentativas(vidas: list[list[dict]]) -> dict:
    """Quantas vezes ele teve a fruta por perto e quantas comeu, em cada situação que importa.

    Azul: chão seco ou molhado. Vermelha: primeira (a última fruta não foi vermelha, ou ele
    ainda não comeu nada nesta vida) ou repetida (a última fruta também foi vermelha).
    """
    conta = {"azul": {s: {"por_perto": 0, "comeu": 0} for s in ("seco", "molhado")},
             "vermelha": {s: {"por_perto": 0, "comeu": 0} for s in ("primeira", "repetida")}}
    for vida in vidas:
        ultima = None
        for t in vida:
            situacoes = {"azul": "molhado" if t["chao_molhado"] else "seco",
                         "vermelha": "repetida" if ultima == "vermelha" else "primeira"}
            for fruta, situacao in situacoes.items():
                if fruta in t["frutas"]:
                    conta[fruta][situacao]["por_perto"] += 1
                    conta[fruta][situacao]["comeu"] += t["acao"] == f"comer_{fruta}"
            if t["acao"].startswith("comer_"):
                ultima = t["acao"].removeprefix("comer_")
    return conta


def provar(teseu: Teseu, fase: str, vezes: int, guardar) -> None:
    """Repete a prova e confere que nenhuma lembrança mudou."""
    antes = dict(teseu.memorias), dict(teseu.diarios)
    for vez in range(1, vezes + 1):
        nota = notas(teseu.fazer_prova({"fase": fase, "vez": vez}))
        if (teseu.memorias, teseu.diarios) != antes:
            raise RuntimeError("a prova mudou a memória ou o diário do Teseu")
        print(f"{fase} {vez}: {nota}", flush=True)
        guardar(nota)


def criar_anotador(pasta: Path, contador: Contador, consultas: list, apertado: dict = APERTADO):
    """Guarda cada consulta no arquivo na hora e para tudo se o plano apertar."""
    trava = threading.Lock()

    def anotar(registro):
        with trava, open(pasta / "conversas.jsonl", "a") as arquivo:
            arquivo.write(json.dumps(registro, ensure_ascii=False) + "\n")
            consultas.append(registro)
        try:
            conferir_plano(registro.get("limite_do_plano"), apertado)
        except PlanoApertado as erro:
            contador.fechar(erro)
            raise
    return anotar


def rodar(cerebro, pasta: Path, memorias: dict, sementes=SEMENTES, limite=LIMITE,
          com_diario=False, provas_antes=2, primeira_vida=2, nome_do_mundo="invertido",
          embaralhar=False, diario_completo=False) -> dict:
    pasta.mkdir(parents=True)
    consultas, contador = [], Contador(limite)
    anotar = criar_anotador(pasta, contador, consultas)
    r = {"mundo": nome_do_mundo, "sementes": list(sementes), "limite": limite, "com_diario": com_diario,
         "embaralhado": embaralhar, "diario_completo": diario_completo,
         "interrompido": None,
         "provas_sem_memoria": [], "vidas": [], "provas_depois": []}

    def salvar():  # depois de cada passo, para uma queda não levar tudo
        r["tentativas"] = contar_tentativas([v["turnos"] for v in r["vidas"]])
        r["consultas"], r["gasto"] = contador.usadas, somar_gasto(consultas)
        (pasta / "resumo.json").write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n")

    def guardar_memorias(momento):
        (pasta / "memorias" / momento).mkdir(parents=True)
        for parte in ORDEM:
            (pasta / "memorias" / momento / f"{parte}.md").write_text(teseu.memorias[parte] + "\n")
            if com_diario:
                diario = pasta / "diarios" / momento / f"{parte}.md"
                diario.parent.mkdir(parents=True, exist_ok=True)
                diario.write_text("\n".join(teseu.diarios[parte]) + "\n")

    def guardar_prova(lista):
        return lambda nota: (r[lista].append(nota), salvar())

    (pasta / "instrucoes.json").write_text(
        json.dumps({n: instrucoes(n, com_diario, diario_completo) for n in ORDEM},
                   ensure_ascii=False, indent=2) + "\n")
    teseu = (TeseuEmbaralhado if embaralhar else Teseu)(
        cerebro, contador, sementes[0], anotar, com_diario, diario_completo)
    reserva = RESERVA + (PROVAS_NO_FIM * PROVA if embaralhar else 0)
    teseu.memorias = dict(memorias)
    guardar_memorias("no_comeco")
    try:
        sem_memoria = Teseu(cerebro, contador, sementes[0], anotar, com_diario, diario_completo)
        provar(sem_memoria, "prova_sem_memoria", provas_antes,
               guardar_prova("provas_sem_memoria"))
        for numero, semente in enumerate(sementes, primeira_vida):
            print(f"--- vida {numero}, semente {semente}", flush=True)
            mundo = Mundo(semente, MUNDOS[nome_do_mundo])
            teseu.semente = semente
            turnos = viver(teseu, mundo, reserva, {"vida": numero})
            r["vidas"].append({"vida": numero, "semente": semente, "turnos_vividos": mundo.turno,
                               "chegou_ao_fim": mundo.chegou_ao_fim,
                               "cortada_pelo_limite": not mundo.acabou, "turnos": turnos})
            if not mundo.acabou:
                salvar()
                break
            teseu.saber_do_fim(mundo.perceber(), mundo.chegou_ao_fim,
                               {"fase": "fim", "vida": numero})
            guardar_memorias(f"depois_da_vida_{numero}")
            salvar()
        provar(teseu, "prova_depois", PROVAS_NO_FIM, guardar_prova("provas_depois"))
        if embaralhar:
            teseu.embaralhar = False
            r["provas_limpas"] = []
            provar(teseu, "prova_limpa", PROVAS_NO_FIM, guardar_prova("provas_limpas"))
    except Exception as erro:
        r["interrompido"] = f"{type(erro).__name__}: {str(erro)[:300]}"
        guardar_memorias("na_interrupcao")
    salvar()
    return r


def ler_sementes(texto: str) -> tuple[int, ...]:
    """"3007-3011" vira (3007, 3008, 3009, 3010, 3011)."""
    primeira, ultima = map(int, texto.split("-"))
    if ultima < primeira:
        raise ValueError("a última semente vem antes da primeira")
    return tuple(range(primeira, ultima + 1))


def main() -> None:
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--nome", required=True)
    a.add_argument("--diario", action="store_true")
    a.add_argument("--sementes", type=ler_sementes, default=SEMENTES_DO_DIARIO,
                   help="climas das vidas, só com --diario. Exemplo: 3007-3011")
    a.add_argument("--mundo", choices=MUNDOS, default="invertido")
    a.add_argument("--embaralhar", action="store_true")
    a.add_argument("--completo", action="store_true")
    args = a.parse_args()
    if not args.diario and (args.sementes != SEMENTES_DO_DIARIO or args.mundo != "invertido"
                            or args.embaralhar or args.completo):
        a.error("--sementes, --mundo, --embaralhar e --completo só valem com --diario")
    pasta = RESULTADOS / args.nome
    if pasta.exists():
        a.error(f"{args.nome} já existe. Resultado antigo não se apaga: use outro nome.")
    if args.diario:
        r = rodar(CerebroClaude(), pasta, dict.fromkeys(ORDEM, ""), args.sementes,
                  com_diario=True, provas_antes=0 if args.embaralhar else 3, primeira_vida=1,
                  nome_do_mundo=args.mundo, embaralhar=args.embaralhar,
                  diario_completo=args.completo)
    else:  # a vida 1 foi a do piloto
        r = rodar(CerebroClaude(), pasta, ler_memorias(PILOTO / "memorias" / "depois_da_vida"))
    print(json.dumps({k: r[k] for k in ("tentativas", "consultas", "interrompido", "gasto")},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
