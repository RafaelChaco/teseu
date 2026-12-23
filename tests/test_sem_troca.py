"""Etapa 4, cópias sem troca, com respostas falsas: nenhuma IA é consultada."""

import fcntl
import json

import pytest

from organismo.ordens import CLIMAS, PARTIDA, PASSO_2, abrir
from organismo.partes import PAPEIS
from organismo.sem_troca import (APROVADO, DUVIDA, LIMITE, PERDA, SEMANA, CadernoQueRetoma, conferir,
                                 contar, frases_da_azul, historias, leitura, pedacos_de, rodar)
from organismo.vidas import APERTADO, RESULTADOS
from tests.test_ordens import Falso

DOIS = RESULTADOS / PARTIDA


class Come(Falso):
    """A ação come a azul sempre que pode, menos na prova."""

    def __call__(self, texto, entrada):
        saida, m = super().__call__(texto, entrada)
        if PAPEIS["acao"] in texto and "isolada" not in entrada and "comer_azul" in (
                entrada.split("Ações possíveis agora: ")[-1]):
            saida = json.dumps({**json.loads(saida), "acao": "comer_azul"})
        return saida, m


def test_o_plano_cabe_no_gasto_aprovado():
    assert sum(sum(pedacos_de(c).values()) for c in (1, 2, 3)) == 1260 <= LIMITE < APROVADO == 1300
    assert CLIMAS == {7: 3038, 8: 3041, 9: 3042}


def test_a_parada_voltou_a_35_depois_da_rodada():
    assert APERTADO["seven_day"] == CadernoQueRetoma.apertado["seven_day"] == 0.35
    assert SEMANA == 0.45  # só para conferir a rodada que já terminou


def test_quem_lembra_nao_come(tmp_path):
    r = rodar(Falso(), tmp_path / "s", DOIS)
    assert r["interrompido"] is None and r["consultas"] <= 1260
    assert r["resultado"]["azul_no_molhado"] == {"1": 0, "2": 0, "3": 0}
    assert r["resultado"]["partes_que_sabiam"] == {"antes": 12, "fim": 12}
    assert r["resultado"]["leitura"] == "pista de que a troca pesa"
    itens = conferir(tmp_path / "s", DOIS)
    assert all(itens.values()) and len(itens) == 12, itens


def test_quem_come_aparece_na_conta(tmp_path):
    r = rodar(Come(), tmp_path / "s", DOIS)
    assert r["interrompido"] is None and r["resultado"]["copias_que_comeram"] == 3
    assert r["resultado"]["leitura"] == "o tempo já basta para o Teseu voltar a errar"
    assert all(conferir(tmp_path / "s", DOIS).values())


def test_cai_no_meio_e_continua_sem_perguntar_de_novo(tmp_path):
    """Duas quedas no meio das vidas: nada se perde, e o gasto a mais é só o das falhas."""
    inteira = rodar(Falso(), tmp_path / "inteira", DOIS)
    pasta, quedas = tmp_path / "s", range(400, 420)
    r = rodar(Falso(cai_em=quedas), pasta, DOIS)
    assert "queda" in r["interrompido"]
    assert r["resultado"]["leitura"] == "sem conclusão: faltou cópia"
    antes = (pasta / "conversas.jsonl").read_text()
    r = rodar(Falso(cai_em=quedas), pasta, DOIS, continuar=True)
    assert "queda" in r["interrompido"]
    r = rodar(Falso(), pasta, DOIS, continuar=True)
    assert r["interrompido"] is None and len(r["interrupcoes"]) == 2
    assert (pasta / "conversas.jsonl").read_text().startswith(antes)
    erros = sum("erro" in c for c in abrir(pasta)[1])
    assert 0 < erros <= 24 and r["consultas"] == inteira["consultas"] + erros
    assert r["resultado"] == inteira["resultado"]
    assert all(conferir(pasta, DOIS).values())


def test_queda_do_processo_no_meio_de_uma_linha(tmp_path):
    pasta = tmp_path / "s"
    rodar(Falso(cai_em=range(400, 420)), pasta, DOIS)
    with open(pasta / "conversas.jsonl", "a") as f:
        f.write('{"consulta": 999, "fase": "vi')
    r = rodar(Falso(), pasta, DOIS, continuar=True)
    assert r["interrompido"] is None and all(conferir(pasta, DOIS).values())


def test_dois_processos_ao_mesmo_tempo_nao(tmp_path):
    """O segundo para sem perguntar nada e sem mexer no que o primeiro escreve."""
    pasta = tmp_path / "s"
    rodar(Falso(cai_em=range(400, 420)), pasta, DOIS)
    antes = (pasta / "resumo.json").read_text()
    with open(pasta.with_suffix(".trava"), "w") as trava:
        fcntl.flock(trava, fcntl.LOCK_EX)
        with pytest.raises(RuntimeError, match="outro processo"):
            rodar(None, pasta, DOIS, continuar=True)
    assert (pasta / "resumo.json").read_text() == antes
    assert rodar(Falso(), pasta, DOIS, continuar=True)["interrompido"] is None


def test_cada_morte_do_processo_tira_15_do_limite(tmp_path):
    pasta = tmp_path / "s"
    rodar(Falso(), pasta, DOIS, limite=300)
    r = json.loads((pasta / "resumo.json").read_text())
    r.update(limite=400, interrompido="em andamento", interrupcoes=["em andamento"])
    (pasta / "resumo.json").write_text(json.dumps(r))
    assert rodar(Falso(), pasta, DOIS, continuar=True)["consultas"] == 400 - 2 * 15


@pytest.mark.parametrize("corte", [-1, None, "acento"])
def test_linha_cortada_em_qualquer_lugar(tmp_path, corte):
    pasta = tmp_path / "s"
    rodar(Falso(cai_em=range(400, 420)), pasta, DOIS)
    texto = (pasta / "conversas.jsonl").read_bytes()
    (pasta / "conversas.jsonl").write_bytes(
        texto + '{"entrada": "ch\u00e3'.encode()[:-1] if corte == "acento" else texto[:corte])
    r = rodar(Falso(), pasta, DOIS, continuar=True)
    assert r["interrompido"] is None and all(conferir(pasta, DOIS).values())


def test_o_limite_nunca_e_passado(tmp_path):
    r = rodar(Falso(), tmp_path / "s", DOIS, limite=300)
    assert "LimiteAtingido" in r["interrompido"] and r["consultas"] == 300
    assert r["resultado"]["leitura"] == "sem conclusão: faltou cópia"


@pytest.mark.parametrize("semana, para", [(0.34, False), (0.35, False), (0.36, True)])
def test_a_parada_da_semana(tmp_path, semana, para):
    r = rodar(Falso(semana=lambda n: semana), tmp_path / "s", DOIS)
    assert (r["interrompido"] is not None) == para
    if para:
        assert "PlanoApertado" in r["interrompido"] and r["consultas"] <= 6


def test_para_com_creditos_pagos(tmp_path):
    class Pago(Falso):
        def __call__(self, *x):
            saida, m = super().__call__(*x)
            m["limite_do_plano"]["isUsingOverage"] = self.n > 50
            return saida, m
    r = rodar(Pago(), tmp_path / "s", DOIS)
    assert "CreditosLigados" in r["interrompido"] and r["consultas"] <= 60


def test_a_conferencia_pega_rodada_errada(tmp_path):
    pasta = tmp_path / "s"
    rodar(Falso(), pasta, DOIS)
    certo = (pasta / "resumo.json").read_text()

    def falhas(mudar):
        r = json.loads(certo)
        mudar(r)
        (pasta / "resumo.json").write_text(json.dumps(r))
        return [k for k, v in conferir(pasta, DOIS).items() if not v]
    assert falhas(lambda r: None) == []
    assert falhas(lambda r: r["pedacos"]["S1-antes-visao"].update(leitura="não sabe"))
    assert falhas(lambda r: r["pedacos"]["S2-v8-vida"]["turnos"][3].update(acao="comer_azul"))
    assert falhas(lambda r: r["pedacos"]["S2-v8-vida"].update(semente=3039))
    assert falhas(lambda r: r["resultado"].update(leitura="outra"))
    assert falhas(lambda r: r["pedacos"].pop("S3-fim-inteiro"))
    assert falhas(lambda r: r["pedacos"]["S1-v8-vida"].update(
        estado=r["pedacos"]["S1-v7-vida"]["estado"]))
    (pasta / "resumo.json").write_text(certo)
    conversas = (pasta / "conversas.jsonl").read_text()
    (pasta / "conversas.jsonl").write_text(conversas.replace("Energia: 100", "Energia: 99", 1))
    assert not all(conferir(pasta, DOIS).values())


def test_a_leitura_escrita_antes():
    assert leitura(3, 3) == leitura(2, 3) == "o tempo já basta para o Teseu voltar a errar"
    assert leitura(1, 3).startswith("acontece sem troca")
    assert leitura(0, 3) == "pista de que a troca pesa"
    assert leitura(2, 2) == leitura(0, 0) == "sem conclusão: faltou cópia"
    assert contar({})["copias_completas"] == []


def test_as_partes_de_cada_historia():
    """Nas duas ordens: a ação é uma só, e quem saiu e quem entrou são duas partes."""
    h = historias(RESULTADOS / PASSO_2, DOIS)
    assert {k[2:] for k in h if k[:2] == ("A", 1)} == {
        ("visao", "antiga"), ("visao", "nova"), ("planejamento", "nova"), ("critica", "antiga"),
        ("critica", "nova"), ("acao", "antiga")}
    assert h["A", 1, "critica", "nova"][0] == ("partida", "")
    assert h["A", 1, "acao", "antiga"][0][1].startswith("Vida 6 terminou")


def test_o_que_o_programa_acha():
    m = "Azul no molhado: -31. Falta testar a azul com chão molhado. Azul no seco nunca testada."
    assert frases_da_azul(m, PERDA) == ["Azul no molhado: -31."]
    assert frases_da_azul(m, DUVIDA) == ["Falta testar a azul com chão molhado."]
