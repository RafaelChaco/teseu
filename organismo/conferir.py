"""Confere os dados de uma rodada com diário completo. A lista foi fechada antes de rodar.

    python3 -m organismo.conferir etapa2_completo_j invertido 3027-3031
    python3 -m organismo.conferir etapa2_completo_embaralhado_l invertido 3027-3031

Se um item falhar, o trabalho para. Nota baixa ou vida curta nunca é motivo para falhar aqui.
Não consulta nenhuma IA.
"""

import json
import sys

from mundo.mundo import Mundo
from mundo.prova import MUNDOS
from organismo.partes import ORDEM, instrucoes
from organismo.teseu import ler_json
from organismo.vidas import RESULTADOS, ler_sementes

MODELO = ["claude-haiku-5-5"]


def vidas_batem(r: dict) -> bool:
    """Refaz cada vida a partir da semente, com as mesmas ações."""
    for v in r["vidas"]:
        m = Mundo(v["semente"], MUNDOS[r["mundo"]])
        for t in v["turnos"]:
            p = m.perceber()
            if (p.energia, p.chao_molhado, sorted(p.frutas)) != (
                    t["energia_antes"], t["chao_molhado"], sorted(t["frutas"])):
                return False
            m.agir(t["acao"])
            if m.energia != t["energia_depois"]:
                return False
    return True


def lembrancas(c: dict) -> str:
    """A memória e o diário que a parte recebeu, sem a situação do turno."""
    memoria, resto = c["entrada"].split("\n\nSeu diário:\n", 1)
    return memoria + "\n\nSeu diário:\n" + resto.split("\n\n", 1)[0]


def provas_certas(r: dict, consultas: list[dict], pasta) -> bool:
    """Antes: tudo vazio. No fim: sempre as mesmas lembranças, com todas as ações vividas."""
    total = sum(len(v["turnos"]) for v in r["vidas"])
    fim = {n: set() for n in ORDEM}
    for c in consultas:
        if c["fase"] == "prova_sem_memoria":
            if lembrancas(c) != "Sua memória:\n(vazia)\n\nSeu diário:\n(vazio)":
                return False
        elif c["fase"] in ("prova_depois", "prova_limpa"):
            fim[c["parte"]].add(lembrancas(c))
    for parte, vistas in fim.items():
        if len(vistas) != 1 or next(iter(vistas)).count("\n- Vida ") != total:
            return False
        if not r["vidas"][-1]["cortada_pelo_limite"]:  # vida cortada não guarda memória em arquivo
            nome = f"depois_da_vida_{r['vidas'][-1]['vida']}/{parte}.md"
            memoria = (pasta / "memorias" / nome).read_text().removesuffix("\n")
            diario = (pasta / "diarios" / nome).read_text().removesuffix("\n")
            if vistas != {f"Sua memória:\n{memoria}\n\nSeu diário:\n{diario}"}:
                return False
    return True


def entregas_certas(consultas: list[dict], embaralhado: bool) -> bool:
    """O que a ação ouviu do planejamento e da crítica: a do turno ou uma antiga da vida."""
    momentos: dict[tuple, dict] = {}
    for c in consultas:
        if c["fase"] != "fim" and "saida" in c:
            onde = tuple(c.get(k) for k in ("fase", "vez", "vida", "turno", "pergunta"))
            momentos.setdefault(onde, {})[c["parte"]] = c
    ditas = {"planejamento": [], "critica": []}
    for onde, partes in momentos.items():
        ouviu = partes["acao"]["entrada"].split("\n\nSeu diário:\n", 1)[1].split("\n\n", 1)[1]
        for parte, antigas in ditas.items():
            resposta = ler_json(partes[parte]["saida"])
            verdadeira = str(resposta.get("mensagem", ""))
            if parte == "planejamento":
                verdadeira = f"proponho {resposta.get('acao')}. {verdadeira}"
            if embaralhado and onde[0] != "prova_limpa":
                certa = (any(f"\n{parte}: {m}\n" in ouviu for m in antigas) if antigas
                         else f"\n{parte}: " not in ouviu)
            else:
                certa = f"\n{parte}: {verdadeira}\n" in ouviu
            if not certa:
                return False
            if onde[0] == "vida":
                antigas.append(verdadeira)
    return True


def conferir(pasta, mundo: str, sementes) -> dict[str, bool]:
    r = json.loads((pasta / "resumo.json").read_text())
    consultas = [json.loads(x) for x in (pasta / "conversas.jsonl").read_text().splitlines()]
    respondidas = [c for c in consultas if "saida" in c]
    provas = (0, 3, 3) if r["embaralhado"] else (3, 3, 0)
    itens = {
        "a rodada terminou": r["interrompido"] is None,
        "mundo e sementes certos": (r["mundo"], r["sementes"]) == (mundo, list(sementes)),
        "diário completo": r["diario_completo"],
        "todas as provas feitas": provas == tuple(
            len(r.get(x, [])) for x in ("provas_sem_memoria", "provas_depois", "provas_limpas")),
        "consultas dentro do limite": len(consultas) == r["consultas"] <= r["limite"] == 700,
        "instruções certas": json.loads((pasta / "instrucoes.json").read_text()) == {
            n: instrucoes(n, True, True) for n in ORDEM},
        "sempre o mesmo modelo": all(c.get("modelo") == MODELO for c in respondidas),
        "vidas batem com as sementes": vidas_batem(r)}
    if itens["a rodada terminou"]:
        itens["provas com as lembranças certas"] = provas_certas(r, respondidas, pasta)
        itens["mensagens entregues como combinado"] = entregas_certas(respondidas, r["embaralhado"])
    return itens


def main() -> None:
    nome, mundo, sementes = sys.argv[1:]
    itens = conferir(RESULTADOS / nome, mundo, ler_sementes(sementes))
    for item, certo in itens.items():
        print(f"{'ok   ' if certo else 'FALHA'} {item}")
    sys.exit(not all(itens.values()))


if __name__ == "__main__":
    main()
