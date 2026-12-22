"""Teste das várias vidas: o mesmo Teseu do piloto vive mais 5 vidas no mundo invertido.

    python3 -m organismo.vidas --nome etapa2_cinco_vidas

Ordem: 2 provas de um Teseu sem memória (com a do piloto, são 3), as 5 vidas e 3 provas do
Teseu que viveu. As provas usam uma cópia das memórias, e o programa confere isso cada vez.

No pior caso gasta 60 + 5 x 110 + 90 = 700 consultas. Se houver erros no caminho, a última
vida é cortada antes, para as 3 provas do fim caberem sempre.
"""

import argparse
import json
import threading
from pathlib import Path

from mundo.mundo import Mundo
from mundo.prova import MUNDOS
from organismo.cerebro import CerebroClaude, Contador
from organismo.partes import ORDEM, instrucoes
from organismo.piloto import PROVA, UMA_RODADA, notas, somar_gasto, viver
from organismo.teseu import Teseu

RESULTADOS = Path(__file__).parent.parent / "resultados"
PILOTO = RESULTADOS / "etapa2_piloto"
LIMITE = 700
SEMENTES = (3002, 3003, 3004, 3005, 3006)  # o clima de cada vida
PROVAS_SEM_MEMORIA, PROVAS_NO_FIM = 2, 3
# Um turno só começa se depois dele ainda couberem o aviso do fim e as provas do fim.
RESERVA = UMA_RODADA + UMA_RODADA + PROVAS_NO_FIM * PROVA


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
    antes = dict(teseu.memorias)
    for vez in range(1, vezes + 1):
        nota = notas(teseu.fazer_prova({"fase": fase, "vez": vez}))
        if teseu.memorias != antes:
            raise RuntimeError("a prova mudou a memória do Teseu")
        print(f"{fase} {vez}: {nota}", flush=True)
        guardar(nota)


def rodar(cerebro, pasta: Path, memorias: dict, sementes=SEMENTES, limite=LIMITE) -> dict:
    pasta.mkdir(parents=True)
    trava, consultas = threading.Lock(), []
    contador = Contador(limite)
    r = {"mundo": "invertido", "sementes": list(sementes), "limite": limite, "interrompido": None,
         "provas_sem_memoria": [], "vidas": [], "provas_depois": []}

    def anotar(registro):
        with trava, open(pasta / "conversas.jsonl", "a") as arquivo:
            arquivo.write(json.dumps(registro, ensure_ascii=False) + "\n")
            consultas.append(registro)

    def salvar():  # depois de cada passo, para uma queda não levar tudo
        r["tentativas"] = contar_tentativas([v["turnos"] for v in r["vidas"]])
        r["consultas"], r["gasto"] = contador.usadas, somar_gasto(consultas)
        (pasta / "resumo.json").write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n")

    def guardar_memorias(momento):
        (pasta / "memorias" / momento).mkdir(parents=True)
        for parte in ORDEM:
            (pasta / "memorias" / momento / f"{parte}.md").write_text(teseu.memorias[parte] + "\n")

    def guardar_prova(lista):
        return lambda nota: (r[lista].append(nota), salvar())

    (pasta / "instrucoes.json").write_text(
        json.dumps({n: instrucoes(n) for n in ORDEM}, ensure_ascii=False, indent=2) + "\n")
    teseu = Teseu(cerebro, contador, sementes[0], anotar)
    teseu.memorias = dict(memorias)
    guardar_memorias("no_comeco")
    try:
        sem_memoria = Teseu(cerebro, contador, sementes[0], anotar)
        provar(sem_memoria, "prova_sem_memoria", PROVAS_SEM_MEMORIA,
               guardar_prova("provas_sem_memoria"))
        for numero, semente in enumerate(sementes, 2):  # a vida 1 foi a do piloto
            print(f"--- vida {numero}, semente {semente}", flush=True)
            mundo = Mundo(semente, MUNDOS["invertido"])
            teseu.semente = semente
            turnos = viver(teseu, mundo, RESERVA, {"vida": numero})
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
    except Exception as erro:
        r["interrompido"] = f"{type(erro).__name__}: {str(erro)[:300]}"
        guardar_memorias("na_interrupcao")
    salvar()
    return r


def main() -> None:
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--nome", required=True)
    args = a.parse_args()
    pasta = RESULTADOS / args.nome
    if pasta.exists():
        a.error(f"{args.nome} já existe. Resultado antigo não se apaga: use outro nome.")
    r = rodar(CerebroClaude(), pasta, ler_memorias(PILOTO / "memorias" / "depois_da_vida"))
    print(json.dumps({k: r[k] for k in ("tentativas", "consultas", "interrompido", "gasto")},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
