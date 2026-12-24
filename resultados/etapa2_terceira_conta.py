"""Quantos pares a terceira tentativa da etapa 2 precisa? Conta sem IA, feita antes de rodar.

    python3 resultados/etapa2_terceira_conta.py

Sorteia Teseus com a mesma variação dos nove já gravados no mundo invertido e aplica a regra do
plano. Um par é um Teseu com a conversa normal e outro embaralhado, no mesmo clima.
"""

import json
import random
from itertools import product
from pathlib import Path
from statistics import mean

AQUI = Path(__file__).resolve().parent
NORMAIS = ("etapa2_diario", "etapa2_repeticao_b", "etapa2_repeticao_c", "etapa2_completo_j", "etapa2_completo_k")
EMBARALHADOS = ("etapa2_embaralhado_f", "etapa2_embaralhado_g", "etapa2_completo_embaralhado_l", "etapa2_completo_embaralhado_m")
SEMENTE, VEZES = 20261224, 4000


def medidas(nome: str) -> tuple[float, float]:
    r = json.loads((AQUI / nome / "resumo.json").read_text())
    return (mean(sum(p[r["mundo"]].values()) for p in r["provas_depois"]),
            mean(v["turnos_vividos"] for v in r["vidas"]))


def sobras(nomes) -> list[tuple[float, float]]:
    """O quanto cada Teseu se afasta da média do grupo dele."""
    m = [medidas(n) for n in nomes]
    nota, vida = mean(x[0] for x in m), mean(x[1] for x in m)
    corrige = (len(m) / (len(m) - 1)) ** 0.5   # poucos Teseus parecem variar menos do que variam
    return [((a - nota) * corrige, (b - vida) * corrige) for a, b in m]


def sorte(pioras: list[float]) -> float:
    """Trocando os rótulos de cada par, em quantos casos a piora média sairia tão grande?"""
    total = sum(pioras)
    casos = [sum(s * p for s, p in zip(sinais, pioras)) for sinais in product((1, -1), repeat=len(pioras))]
    return sum(c >= total - 1e-9 for c in casos) / len(casos)


def nova(quedas) -> bool:
    # A nota precisa cair pelo menos 1/3 de ponto: só viver menos turnos não basta.
    return (mean(q[0] for q in quedas) >= 1 / 3 and mean(q[1] for q in quedas) > 0
            and sorte([n + t / 3 for n, t in quedas]) <= 0.05)


def antiga(quedas) -> bool:
    return all(n > 0 and t > 0 for n, t in quedas)


if __name__ == "__main__":
    variacao, r = sobras(NORMAIS) + sobras(EMBARALHADOS), random.Random(SEMENTE)
    velhos = [("etapa2_repeticao_b", "etapa2_embaralhado_f"), ("etapa2_repeticao_c", "etapa2_embaralhado_g"),
              ("etapa2_completo_j", "etapa2_completo_embaralhado_l"), ("etapa2_completo_k", "etapa2_completo_embaralhado_m")]
    print("Quedas já vistas (nota, turnos):", [tuple(round(a - b, 1) for a, b in zip(medidas(n), medidas(e))) for n, e in velhos])
    print(f"Semente {SEMENTE}, {VEZES} sorteios por linha\n")
    print("queda real (nota, turnos) | regra antiga, 2 pares | regra nova com 5, 6 e 8 pares | 6 pares, se variarem 30% mais")
    for nota, vida in ((0, 0), (0, 5), (0.5, 1.5), (0.7, 2.4), (1, 3), (1.5, 5), (2, 8)):
        linha = []
        for regra, pares, mais in ((antiga, 2, 1), (nova, 5, 1), (nova, 6, 1), (nova, 8, 1), (nova, 6, 1.3)):
            certo = 0
            for _ in range(VEZES):
                quedas = []
                for _ in range(pares):
                    a, b = r.choice(variacao), r.choice(variacao)
                    quedas.append(((a[0] - b[0]) * mais + nota, (a[1] - b[1]) * mais + vida))
                certo += regra(quedas)
            linha.append(f"{certo / VEZES:.0%}")
        print(f"{nota}, {vida} | " + " | ".join(linha))
