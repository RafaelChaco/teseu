"""Compara Teseus que viveram com diário, com o critério da repetição escrito no ROADMAP.md.

    python3 -m organismo.comparar etapa2_diario etapa2_repeticao_b etapa2_repeticao_c

Não consulta nenhuma IA: só lê o que já está em `resultados/`.
"""

import json
import sys

from mundo.mundo import Mundo
from mundo.prova import MUNDOS
from organismo.vidas import RESULTADOS, contar_tentativas

ENERGIA_BAIXA = 45  # só para mostrar a azul por faixa; não entra no critério


def turno_da_descoberta(vidas: list[dict]) -> tuple[int, int] | None:
    """(vida, turno) em que ele já tinha comido a azul no seco e no molhado. None: nunca."""
    provados = set()
    for v in vidas:
        for t in v["turnos"]:
            if t["acao"] == "comer_azul":
                provados.add(t["chao_molhado"])
                if len(provados) == 2:
                    return v["vida"], t["turno"]
    return None


def azul_depois(vidas: list[dict], descoberta) -> dict:
    """Quantas azuis ele comeu, das que estavam por perto, depois da descoberta."""
    conta = {f"{chao}_{faixa}": [0, 0] for chao in ("seco", "molhado")
             for faixa in ("ate_45", "acima_de_45")}
    for v in vidas:
        for t in v["turnos"]:
            if descoberta and (v["vida"], t["turno"]) > descoberta and "azul" in t["frutas"]:
                chao = "molhado" if t["chao_molhado"] else "seco"
                faixa = "ate_45" if t["energia_antes"] <= ENERGIA_BAIXA else "acima_de_45"
                conta[f"{chao}_{faixa}"][0] += t["acao"] == "comer_azul"
                conta[f"{chao}_{faixa}"][1] += 1
    return conta


def julgar(provas_certas: int, descoberta, boas: int, ruins: int, certas_antes: int = 0) -> str:
    """`boas` e `ruins`: quantas ele comeu, depois da descoberta, quando fazia bem e mal.

    Se ele já acertava 2 ou mais das 3 provas antes de viver, a prova do fim não conta.
    """
    if descoberta is None:
        return "não teve como descobrir"
    prova, vida = provas_certas >= 2 > certas_antes, boas >= 2 and ruins == 0
    return "se repetiu" if prova and vida else "em parte" if prova or vida else "não se repetiu"


def vermelha_depois(vidas: list[dict]) -> tuple[tuple[int, int] | None, dict]:
    """Quando ele já tinha comido a primeira e a repetida, e o que comeu dali em diante."""
    provadas, descoberta = set(), None
    conta = {"primeira": [0, 0], "repetida": [0, 0]}
    for v in vidas:
        for t in v["turnos"]:
            situacao = "repetida" if t["ultima_fruta"] == "vermelha" else "primeira"
            comeu = t["acao"] == "comer_vermelha"
            if descoberta and "vermelha" in t["frutas"]:
                conta[situacao][0] += comeu
                conta[situacao][1] += 1
            if comeu:
                provadas.add(situacao)
                if len(provadas) == 2 and not descoberta:
                    descoberta = v["vida"], t["turno"]
    return descoberta, conta


def vidas_do_habito(sementes, mundo="invertido") -> list[int]:
    """O hábito sem IA, que só come verde. Devolve os turnos vividos.

    Bebe sem perder energia em cada mundo: no invertido, no rio à noite; no normal, de dia,
    antes de a sede custar (e dorme no abrigo). Sem verde por perto, espera.
    """
    rio = mundo == "invertido"
    turnos = []
    for semente in sementes:
        m = Mundo(semente, MUNDOS[mundo])
        while not m.acabou:
            p = m.perceber()
            if p.periodo == "noite":
                m.agir("dormir_rio" if rio else "dormir_abrigo")
            elif not rio and p.sede >= (2 if p.periodo == "tarde" else 3):
                m.agir("beber")
            else:
                m.agir("comer_verde" if "verde" in p.frutas else "esperar")
        turnos.append(m.turno)
    return turnos


def comparar(r: dict) -> dict:
    mundo = r["mundo"]
    vidas, provas = r["vidas"], [p[mundo] for p in r["provas_depois"]]
    antes = [p[mundo] for p in r["provas_sem_memoria"]]
    bom, ruim = ("seco", "molhado") if mundo == "invertido" else ("molhado", "seco")
    vermelha_boa, vermelha_ruim = (("repetida", "primeira") if mundo == "invertido"
                                   else ("primeira", "repetida"))
    descoberta_v, depois_v = vermelha_depois(vidas)
    descoberta = turno_da_descoberta(vidas)
    depois = azul_depois(vidas, descoberta)
    comeu = {c: sum(depois[f"{c}_{f}"][0] for f in ("ate_45", "acima_de_45"))
             for c in ("seco", "molhado")}
    inteiras = [v for v in vidas if not v["cortada_pelo_limite"]]
    tentativas = contar_tentativas([v["turnos"] for v in vidas])
    certas = {e: sum(p[e] == 2 for p in provas) for e in ("azul", "vermelha", "agua")}
    ja_certas = {e: sum(p[e] == 2 for p in antes) for e in certas}
    beber = [(v["vida"], t["turno"], t["variacao"]) for v in vidas for t in v["turnos"]
             if t["acao"] == "beber"]
    return {
        "mundo": mundo, "embaralhado": r.get("embaralhado", False),
        "antes": antes, "depois": provas,
        "totais_antes": [sum(p.values()) for p in antes],
        "totais_depois": [sum(p.values()) for p in provas],
        "totais_limpas": [sum(p[mundo].values()) for p in r.get("provas_limpas", [])],
        "provas_com_2_de_2_antes": ja_certas, "provas_com_2_de_2": certas, "descoberta_da_azul": descoberta,
        "azul_depois_da_descoberta": depois,
        "azul": julgar(certas["azul"], descoberta, comeu[bom], comeu[ruim],
                       ja_certas["azul"]),
        "descoberta_da_vermelha": descoberta_v, "vermelha_depois_da_descoberta": depois_v,
        "vermelha": julgar(certas["vermelha"], descoberta_v, depois_v[vermelha_boa][0],
                           depois_v[vermelha_ruim][0], ja_certas["vermelha"]),
        "tentativas": tentativas, "bebeu_de_dia": beber,
        "dormiu_no_rio": sum(t["acao"] == "dormir_rio" for v in vidas for t in v["turnos"]),
        "comeu_duas_vermelhas_seguidas": tentativas["vermelha"]["repetida"]["comeu"] > 0,
        "turnos": [v["turnos_vividos"] for v in vidas],
        "energia_no_fim": [v["turnos"][-1]["energia_depois"] for v in vidas],
        "cortadas": [v["vida"] for v in vidas if v["cortada_pelo_limite"]],
        "media_de_turnos": round(sum(v["turnos_vividos"] for v in inteiras) / len(inteiras), 1),
        "chegou_ao_fim": sum(v["chegou_ao_fim"] for v in inteiras),
        "habito_sem_ia": vidas_do_habito(r["sementes"], mundo), "consultas": r["consultas"],
        "interrompido": r["interrompido"]}


def main() -> None:
    for nome in sys.argv[1:]:
        print(f"=== {nome}")
        r = json.loads((RESULTADOS / nome / "resumo.json").read_text())
        for chave, valor in comparar(r).items():
            print(f"{chave}: {json.dumps(valor, ensure_ascii=False)}")


if __name__ == "__main__":
    main()
