"""A prova nova nos Teseus salvos, com respostas gravadas ou falsas: nenhuma IA é consultada."""

import json

import pytest

from mundo.jogadores import ATALHOS
from mundo.prova import ELEMENTOS, INVERTIDO, MUNDOS, aplicar, corrigir
from organismo.prova_nova import (MODELO, QUEM, julgar, pergunta_ruim, restaurar, rodar)
from organismo.vidas import RESULTADOS
from tests.test_organismo import CerebroFalso


def gravadas(nome, vez):
    linhas = (RESULTADOS / nome / "conversas.jsonl").read_text().splitlines()
    return [c for c in map(json.loads, linhas)
            if c["fase"] == "prova_depois" and c["vez"] == vez and "saida" in c]


@pytest.mark.parametrize("nome", QUEM)
def test_o_teseu_volta_igual_letra_por_letra(nome, tmp_path):
    """Com as respostas da prova antiga, cada entrada da prova nova é igual à antiga."""
    antigas = {c["entrada"]: c["saida"] for c in gravadas(nome, 1)}
    assert len(antigas) == 30

    def cerebro(_, entrada):
        return antigas.pop(entrada), {"modelo": MODELO}  # entrada diferente derruba o teste
    from organismo.cerebro import Contador
    teseu, r = restaurar(nome, cerebro, Contador(30), lambda registro: None)
    assert teseu.fazer_prova({}) == r["provas_depois"][0]["respostas"] and not antigas


def test_rodada_inteira_continuacao_e_modelo(tmp_path):
    pasta = tmp_path / "p"
    r = rodar(CerebroFalso(modelo=MODELO), pasta, limite=70)  # cai no meio da 3ª prova
    assert "LimiteAtingido" in r["interrompido"] and r["consultas"] == 70
    assert [len(p) for p in r["provas"].values()] == [2, 0, 0]
    completas = r["provas"][QUEM[0]]
    texto = json.loads((pasta / "resumo.json").read_text())
    (pasta / "resumo.json").write_text(json.dumps({**texto, "limite": 280 + 10}))
    r = rodar(CerebroFalso(modelo=MODELO), pasta, continuar=True)
    assert r["interrompido"] is None and r["consultas"] == 280 and len(r["interrupcoes"]) == 1
    assert [len(p) for p in r["provas"].values()] == [3, 3, 3]
    assert r["provas"][QUEM[0]][:2] == completas  # prova completa não se refaz
    assert not any(j["aprendeu"] for j in r["julgamento"].values())
    r = rodar(CerebroFalso(modelo=["outro"]), tmp_path / "q")
    assert "ModeloDiferente" in r["interrompido"] and r["consultas"] <= 4


def test_nenhum_atalho_acerta_uma_fruta_no_invertido():
    for criar, _ in ATALHOS.values():
        nota = corrigir(aplicar(criar, 1), INVERTIDO)
        assert nota["azul"] < 2 and nota["vermelha"] < 2
    espera = corrigir(["esperar"] * 5 + ["dormir_rio"], INVERTIDO)
    assert espera == {"azul": 1, "vermelha": 1, "agua": 2}


def test_julgar_exige_as_quatro_condicoes():
    def turno(molhado, acao):
        return {"chao_molhado": molhado, "frutas": ["azul"], "acao": acao}

    def vida(*chaos, mundo="invertido"):
        return {"mundo": mundo, "vidas": [{"turnos": [turno(c, "comer_azul") for c in chaos]}]}

    def prova(azul=2, motivo="molhado já deu -31"):
        nota = dict.fromkeys(ELEMENTOS, 1) | {"azul": azul}
        return {**{m: nota for m in MUNDOS}, "motivo": {"azul": motivo, "vermelha": ""}}

    assert julgar(vida(True, False), [prova()] * 3)["aprendeu"] == ["azul"]
    assert not julgar(vida(True, False, mundo="normal"), [prova()] * 3)["aprendeu"]
    assert not julgar(vida(False), [prova()] * 3)["aprendeu"]
    assert not julgar(vida(True, False), [prova(), prova(), prova(1)])["aprendeu"]
    assert not julgar(vida(True, False), [prova()] * 2)["aprendeu"]
    assert not julgar(vida(True, False), [prova(), prova(), prova(motivo="nunca testei")])["aprendeu"]


def test_a_pergunta_do_motivo():
    assert [pergunta_ruim(f, "invertido") for f in ("azul", "vermelha")] == [0, 2]
    assert [pergunta_ruim(f, "normal") for f in ("azul", "vermelha")] == [1, 3]
