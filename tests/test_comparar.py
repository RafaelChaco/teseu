"""O critério da repetição, conferido com o Teseu A, que já tinha resultado."""

import json

import pytest

from organismo.comparar import comparar, julgar_azul, turno_da_descoberta
from organismo.vidas import RESULTADOS


def test_teseu_a_bate_com_a_analise():
    c = comparar(json.loads((RESULTADOS / "etapa2_diario" / "resumo.json").read_text()))
    assert c["descoberta_da_azul"] == (3, 6)
    assert c["azul_depois_da_descoberta"] == {
        "seco_ate_45": [6, 7], "seco_acima_de_45": [0, 7],
        "molhado_ate_45": [0, 2], "molhado_acima_de_45": [0, 14]}
    assert c["provas_com_2_de_2"] == {"azul": 2, "vermelha": 2, "agua": 3}
    assert c["azul"] == "se repetiu" and not c["comeu_duas_vermelhas_seguidas"]
    assert (c["media_de_turnos"], c["chegou_ao_fim"]) == (18.2, 4)
    assert c["habito_sem_ia"] == [21, 21, 21, 20, 21]
    assert [b[:2] for b in c["bebeu_de_dia"]] == [(1, 1), (4, 1)]


@pytest.mark.parametrize("certas, descoberta, seco, molhado, esperado", [
    (3, None, 5, 0, "não teve como descobrir"),  # nota alta sem experiência não conta
    (2, (1, 0), 2, 0, "se repetiu"),
    (2, (1, 0), 1, 0, "em parte"),  # comeu pouco no seco
    (3, (1, 0), 5, 1, "em parte"),  # voltou a comer no molhado
    (1, (1, 0), 2, 0, "em parte"),
    (1, (1, 0), 0, 0, "não se repetiu")])
def test_julgar_azul(certas, descoberta, seco, molhado, esperado):
    assert julgar_azul(certas, descoberta, seco, molhado) == esperado


def test_descoberta_pede_os_dois_chaos():
    def vida(n, *chaos):
        return {"vida": n, "turnos": [{"turno": i, "acao": "comer_azul", "chao_molhado": m}
                                      for i, m in enumerate(chaos)]}
    assert turno_da_descoberta([vida(1, False, False)]) is None
    assert turno_da_descoberta([vida(1, True), vida(2, True, False)]) == (2, 1)
