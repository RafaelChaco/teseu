"""Diz se a etapa 2 cumpre o critério, com as contas escritas no ROADMAP.md antes de rodar.

    python3 -m organismo.criterio                    # as três frases, do Teseu A ao G
    python3 -m organismo.criterio nome_1 nome_2      # só as frases 1 e 3, nestes Teseus
    python3 -m organismo.criterio --completo         # as três frases, com o diário completo

Não consulta nenhuma IA: só lê o que já está em `resultados/`.
"""

import json
import sys

from organismo.vidas import RESULTADOS

A, B, C = "etapa2_diario", "etapa2_repeticao_b", "etapa2_repeticao_c"
D, E = "etapa2_normal_d", "etapa2_normal_e"
PARES = (("etapa2_embaralhado_f", B), ("etapa2_embaralhado_g", C))  # mesmo clima
# O Teseu do diário completo: H e I no mundo normal, J e K no invertido, L e M embaralhados.
H, I, J, K = (f"etapa2_completo_{x}" for x in "hijk")
PARES_COMPLETO = (("etapa2_completo_embaralhado_l", J), ("etapa2_completo_embaralhado_m", K))
FIM = 21


def media(numeros) -> float:
    numeros = list(numeros)
    return sum(numeros) / len(numeros)


def notas(r: dict, quais: str) -> list[int]:
    return [sum(p[r["mundo"]].values()) for p in r[quais]]


def sobrevive_mais(r: dict) -> dict:
    """Frase 1. `cumpre` é None se a vida 1 já chegou ao fim: não dá para medir a subida."""
    turnos = {v["vida"]: v["turnos_vividos"] for v in r["vidas"] if not v["cortada_pelo_limite"]}
    primeira, outras = turnos[1], [t for vida, t in turnos.items() if vida != 1]
    return {"vida_1": primeira, "media_das_outras": round(media(outras), 1),
            "todas_maiores": min(outras) > primeira,
            "cumpre": None if primeira >= FIM else media(outras) > primeira}


def nota_sobe(r: dict) -> dict:
    """Frase 3."""
    antes, depois = notas(r, "provas_sem_memoria"), notas(r, "provas_depois")
    return {"antes": antes, "depois": depois, "todas_maiores": min(depois) > max(antes),
            "cumpre": media(depois) > media(antes)}


def quedas(embaralhado: dict, normal: dict) -> dict:
    """Frase 2, um par. Vida cortada em um dos dois sai da conta dos dois."""
    fora = {v["vida"] for r in (embaralhado, normal) for v in r["vidas"]
            if v["cortada_pelo_limite"]}

    def turnos(r):
        return media(v["turnos_vividos"] for v in r["vidas"] if v["vida"] not in fora)
    nota = media(notas(embaralhado, "provas_depois")), media(notas(normal, "provas_depois"))
    vida = turnos(embaralhado), turnos(normal)
    return {"nota": [round(x, 1) for x in nota], "turnos": [round(x, 1) for x in vida],
            "quedas": (nota[0] < nota[1]) + (vida[0] < vida[1])}


def dizer_se_piorou(total: int) -> str:
    return {4: "piorou", 3: "não ficou claro"}.get(total, "não mostrou piora")


def ler(nome: str) -> dict:
    r = json.loads((RESULTADOS / nome / "resumo.json").read_text())
    assert r["interrompido"] is None, f"{nome} não terminou: sem veredito"
    return r


def frases_1_e_3(nomes) -> dict[str, list]:
    frases = {"1. sobrevive mais": [], "3. a nota sobe": []}
    for nome in nomes:
        r = ler(nome)
        for frase, conta in zip(frases, (sobrevive_mais(r), nota_sobe(r))):
            frases[frase].append(conta["cumpre"])
            print(f"{frase} | {nome}: {json.dumps(conta, ensure_ascii=False)}")
    return frases


def main() -> None:
    completo = sys.argv[1:] == ["--completo"]
    if len(sys.argv) > 1 and not completo:
        for frase, lista in frases_1_e_3(sys.argv[1:]).items():
            print(f"{frase}: {'cumpre' if all(x is True for x in lista) else 'NÃO cumpre'}")
        return
    frases = frases_1_e_3((H, I, J, K) if completo else (A, B, C, D, E))
    total = 0
    for embaralhado, normal in PARES_COMPLETO if completo else PARES:
        conta = quedas(ler(embaralhado), ler(normal))
        total += conta["quedas"]
        print(f"2. piora embaralhado | {embaralhado} e {normal}: {json.dumps(conta)}")
    piorou = dizer_se_piorou(total)
    cumpre = {nome: all(x is True for x in lista) for nome, lista in frases.items()}
    cumpre["2. piora embaralhado"] = piorou == "piorou"
    print(f"\nEmbaralhado: {total} quedas de 4, {piorou}")
    for nome in sorted(cumpre):
        print(f"{nome}: {'cumpre' if cumpre[nome] else 'NÃO cumpre'}")
    print(f"A etapa 2 {'cumpre' if all(cumpre.values()) else 'NÃO cumpre'} o critério")


if __name__ == "__main__":
    main()
