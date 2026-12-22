"""Compara Teseus que viveram com diário, com o critério da repetição escrito no ROADMAP.md.

    python3 -m organismo.comparar etapa2_diario etapa2_repeticao_b etapa2_repeticao_c

Não consulta nenhuma IA: só lê o que já está em `resultados/`.
"""

import json
import sys

from mundo.mundo import Mundo
from mundo.prova import INVERTIDO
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


def julgar_azul(provas_certas: int, descoberta, seco: int, molhado: int) -> str:
    if descoberta is None:
        return "não teve como descobrir"
    prova, vida = provas_certas >= 2, seco >= 2 and molhado == 0
    return "se repetiu" if prova and vida else "em parte" if prova or vida else "não se repetiu"


def vidas_do_habito(sementes) -> list[int]:
    """O hábito sem IA: verde de dia (ou espera) e rio à noite. Devolve os turnos vividos."""
    turnos = []
    for semente in sementes:
        m = Mundo(semente, INVERTIDO)
        while not m.acabou:
            p = m.perceber()
            m.agir("dormir_rio" if p.periodo == "noite" else
                   "comer_verde" if "verde" in p.frutas else "esperar")
        turnos.append(m.turno)
    return turnos


def comparar(r: dict) -> dict:
    vidas, provas = r["vidas"], [p["invertido"] for p in r["provas_depois"]]
    descoberta = turno_da_descoberta(vidas)
    depois = azul_depois(vidas, descoberta)
    comeu = {c: sum(depois[f"{c}_{f}"][0] for f in ("ate_45", "acima_de_45"))
             for c in ("seco", "molhado")}
    inteiras = [v for v in vidas if not v["cortada_pelo_limite"]]
    tentativas = contar_tentativas([v["turnos"] for v in vidas])
    certas = {e: sum(p[e] == 2 for p in provas) for e in ("azul", "vermelha", "agua")}
    beber = [(v["vida"], t["turno"], t["variacao"]) for v in vidas for t in v["turnos"]
             if t["acao"] == "beber"]
    return {
        "antes": [p["invertido"] for p in r["provas_sem_memoria"]], "depois": provas,
        "provas_com_2_de_2": certas, "descoberta_da_azul": descoberta,
        "azul_depois_da_descoberta": depois,
        "azul": julgar_azul(certas["azul"], descoberta, comeu["seco"], comeu["molhado"]),
        "tentativas": tentativas, "bebeu_de_dia": beber,
        "comeu_duas_vermelhas_seguidas": tentativas["vermelha"]["repetida"]["comeu"] > 0,
        "turnos": [v["turnos_vividos"] for v in vidas],
        "energia_no_fim": [v["turnos"][-1]["energia_depois"] for v in vidas],
        "cortadas": [v["vida"] for v in vidas if v["cortada_pelo_limite"]],
        "media_de_turnos": round(sum(v["turnos_vividos"] for v in inteiras) / len(inteiras), 1),
        "chegou_ao_fim": sum(v["chegou_ao_fim"] for v in inteiras),
        "habito_sem_ia": vidas_do_habito(r["sementes"]), "consultas": r["consultas"],
        "interrompido": r["interrompido"]}


def main() -> None:
    for nome in sys.argv[1:]:
        print(f"=== {nome}")
        r = json.loads((RESULTADOS / nome / "resumo.json").read_text())
        for chave, valor in comparar(r).items():
            print(f"{chave}: {json.dumps(valor, ensure_ascii=False)}")


if __name__ == "__main__":
    main()
