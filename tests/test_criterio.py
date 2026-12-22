"""As contas do critério da etapa 2, com números inventados e com A, B e C."""

import json

import pytest

from organismo.criterio import A, B, C, dizer_se_piorou, nota_sobe, quedas, sobrevive_mais
from organismo.vidas import RESULTADOS


def teseu(turnos, depois=(4, 4, 4), antes=(3, 3, 3), cortadas=()):
    def provas(ns):
        return [{"invertido": {"azul": n}} for n in ns]
    return {"mundo": "invertido", "provas_sem_memoria": provas(antes),
            "provas_depois": provas(depois),
            "vidas": [{"vida": i, "turnos_vividos": t, "cortada_pelo_limite": i in cortadas}
                      for i, t in enumerate(turnos, 1)]}


@pytest.mark.parametrize("turnos, cortadas, cumpre", [
    ((5, 6, 6, 6, 6), (), True), ((8, 8, 8, 8, 8), (), False), ((21, 21, 21, 21, 21), (), None),
    ((10, 11, 11, 11, 2), (5,), True)])  # a vida cortada fica fora
def test_sobrevive_mais(turnos, cortadas, cumpre):
    assert sobrevive_mais(teseu(turnos, cortadas=cortadas))["cumpre"] is cumpre


def test_nota_sobe_nao_aceita_empate():
    assert nota_sobe(teseu([5], (3, 3, 4)))["cumpre"]
    assert not nota_sobe(teseu([5], (3, 3, 3)))["cumpre"]


def test_quedas_nao_contam_empate_e_tiram_a_vida_cortada_dos_dois():
    normal = teseu((10, 10, 10, 10, 21))
    assert quedas(teseu((10, 10, 10, 10, 21)), normal)["quedas"] == 0
    assert quedas(teseu((9, 10, 10, 10, 21), (4, 4, 3)), normal)["quedas"] == 2
    assert quedas(teseu((10, 10, 10, 10, 3), cortadas=(5,)), normal)["quedas"] == 0
    assert [dizer_se_piorou(n) for n in (4, 3, 2, 0)] == [
        "piorou", "não ficou claro", "não mostrou piora", "não mostrou piora"]


@pytest.mark.parametrize("nome", [A, B, C])
def test_a_b_e_c_subiram(nome):
    r = json.loads((RESULTADOS / nome / "resumo.json").read_text())
    assert sobrevive_mais(r)["cumpre"] and nota_sobe(r)["cumpre"]
