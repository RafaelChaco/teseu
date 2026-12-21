"""Testes do mundo. As sementes daqui (900000+) não são usadas nos relatórios."""

import dataclasses

import pytest

from mundo.jogadores import FIXAS, HABITOS, IGNORAM_AZUL, IGNORAM_VERMELHA, PRINCIPAIS, SEM_UMA_REGRA, Sabio
from mundo.mundo import Config, Mundo, Percepcao
from mundo.regras import Regras, Situacao
from mundo.relatorio import falhas_de_vida, viver

SEMENTE = 900000
SEMPRE_FRUTAS = dict(chance_verde=1, chance_vermelha=1, chance_azul=1)
SECO = Config(chance_chuva=0, **SEMPRE_FRUTAS)
MOLHADO = Config(chance_chuva=1, **SEMPRE_FRUTAS)

# Tirados da Config, para os testes não quebrarem quando um número do mundo muda.
C = Config()
CUSTO = -C.custo_do_turno
RUIM = CUSTO - C.perda_fruta_ruim


def mundo(config=SECO, energia=50, **regras):
    m = Mundo(SEMENTE, Regras(**regras), config)
    m.energia = energia
    return m


# --- fruta azul ---

def test_azul_faz_mal_no_seco_e_bem_no_molhado():
    assert mundo(SECO).agir("comer_azul") == RUIM
    assert mundo(MOLHADO).agir("comer_azul") == CUSTO + C.ganho_azul


def test_chao_fica_molhado_exatamente_3_turnos_depois_da_chuva():
    m = mundo(energia=100)
    m._chuva = [False] * (3 + m.config.turnos)
    m._chuva[3 + 1] = True  # chove só no turno 1
    vistos = []
    for _ in range(6):
        p = m.perceber()
        vistos.append((p.chovendo, p.chao_molhado))
        m.agir("dormir_abrigo" if p.periodo == "noite" else "beber")
    assert [c for c, _ in vistos] == [False, True, False, False, False, False]
    assert [w for _, w in vistos] == [False, False, True, True, True, False]


# --- fruta vermelha ---

def test_segunda_vermelha_seguida_faz_mal_mesmo_dias_depois():
    m = mundo()
    assert m.agir("comer_vermelha") == CUSTO + C.ganho_vermelha
    m.agir("beber")
    m.agir("dormir_abrigo")
    assert m.agir("comer_vermelha") == RUIM


def test_outra_fruta_no_meio_zera_a_conta():
    m = mundo()
    m.agir("comer_vermelha")
    m.agir("comer_verde")
    m.agir("dormir_abrigo")
    m.sede = 0
    m.energia = 50
    assert m.agir("comer_vermelha") == CUSTO + C.ganho_vermelha


# --- água, sede e abrigo ---

def test_agua_so_consome_energia_a_noite():
    m = mundo(energia=100)
    assert m.agir("beber") == CUSTO
    assert m.agir("beber") == CUSTO
    assert m.agir("dormir_rio") == CUSTO - C.perda_agua


def test_abrigo_protege_mas_nao_mata_a_sede():
    m = mundo(energia=100)
    m.agir("beber")
    m.agir("beber")
    assert m.agir("dormir_abrigo") == CUSTO
    assert m.sede == 1


def test_sede_so_custa_no_quarto_turno_sem_beber():
    m = mundo(energia=100)
    assert [m.agir(a) for a in ("esperar", "esperar", "dormir_abrigo", "esperar")] == [
        CUSTO, CUSTO, CUSTO, CUSTO - C.perda_sede]


# --- ligar, desligar e trocar ---

def test_cada_regra_pode_ser_desligada():
    assert mundo(azul="sempre_segura").agir("comer_azul") == CUSTO + C.ganho_azul
    m = mundo(vermelha="sempre_segura")
    m.agir("comer_vermelha")
    m.energia = 50
    assert m.agir("comer_vermelha") == CUSTO + C.ganho_vermelha
    m = mundo(energia=100, agua="nunca_custa")
    m.agir("beber")
    m.agir("beber")
    assert m.agir("dormir_rio") == CUSTO


def test_cada_regra_pode_ser_trocada():
    assert mundo(SECO, azul="so_no_seco").agir("comer_azul") == CUSTO + C.ganho_azul
    assert mundo(MOLHADO, azul="so_no_seco").agir("comer_azul") == RUIM
    assert mundo(vermelha="so_depois_de_vermelha").agir("comer_vermelha") == RUIM
    r = Regras(vermelha="so_de_manha", agua="custa_de_dia")
    assert not r.fruta_faz_mal("vermelha", Situacao("manha", False, "vermelha"))
    assert r.fruta_faz_mal("vermelha", Situacao("tarde", False, None))
    assert r.agua_consome(Situacao("tarde", False, None))
    assert not r.agua_consome(Situacao("noite", False, None))


def test_regra_com_nome_errado_avisa():
    with pytest.raises(ValueError):
        Regras(azul="inventada")


# --- o que o jogador percebe ---

def test_percepcao_mostra_a_variacao_logo_depois_da_acao():
    m = mundo()
    variacao = m.agir("comer_azul")
    p = m.perceber()
    assert (p.ultima_acao, p.ultima_variacao) == ("comer_azul", variacao)


def test_a_perda_que_mata_aparece_inteira():
    m = mundo(energia=20)
    assert m.agir("comer_azul") == RUIM
    p = m.perceber()
    assert (p.energia, p.ultima_acao, p.ultima_variacao) == (0, "comer_azul", RUIM)
    assert p.acoes == ()
    assert (p.dia, p.periodo) == (1, "manha")


def test_quem_chega_ao_fim_ve_o_resultado_da_ultima_acao():
    m = next(v for v in (viver(Sabio, s) for s in range(SEMENTE, SEMENTE + 50)) if v.chegou_ao_fim)
    p = m.perceber()
    assert (p.dia, p.periodo, p.acoes) == (C.dias, "noite", ())
    assert p.ultima_acao == "dormir_abrigo"


def test_percepcao_so_tem_os_campos_combinados():
    # Se alguém acrescentar um campo, este teste obriga a pensar se ele entrega a regra.
    assert {c.name for c in dataclasses.fields(Percepcao)} == {
        "dia", "periodo", "chovendo", "chao_molhado", "frutas", "energia", "sede",
        "acoes", "ultima_acao", "ultima_variacao"}


# --- vida e sementes ---

def test_vida_tem_21_decisoes_e_duracao_ajustavel():
    assert Config().turnos == 21
    assert Config(dias=3).turnos == 9


def test_quem_fica_sem_energia_morre():
    m = mundo(energia=C.custo_do_turno)
    m.agir("esperar")
    assert m.acabou and not m.chegou_ao_fim


def test_acao_impossivel_e_recusada():
    with pytest.raises(ValueError):
        mundo().agir("dormir_rio")  # ainda é de manhã


@pytest.mark.parametrize("criar", [*PRINCIPAIS.values(), *FIXAS.values(), *HABITOS.values()])
def test_mesma_semente_repete_a_mesma_vida(criar):
    for s in range(SEMENTE, SEMENTE + 20):
        a, b = viver(criar, s), viver(criar, s)
        assert (a.turno, a.energia, a.ultima_acao) == (b.turno, b.energia, b.ultima_acao)


def test_o_mundo_nao_depende_do_que_o_jogador_faz():
    a, b = Mundo(SEMENTE), Mundo(SEMENTE)
    a.agir("beber"), b.agir("esperar")
    pa, pb = a.perceber(), b.perceber()
    assert (pa.chovendo, pa.chao_molhado, pa.frutas) == (pb.chovendo, pb.chao_molhado, pb.frutas)


# --- jogadores e relatório ---

def test_sao_14_estrategias_fixas_e_3_sabios_incompletos():
    assert len(FIXAS) == 14
    assert len(SEM_UMA_REGRA) == 3


def test_sao_60_habitos_sem_azul_e_22_sem_vermelha():
    assert (len(IGNORAM_AZUL), len(IGNORAM_VERMELHA), len(HABITOS)) == (60, 22, 82)


def test_sabio_nunca_quebra_uma_regra():
    for s in range(SEMENTE, SEMENTE + 200):
        m, sabio, r = Mundo(s), Sabio(s), Regras()
        while not m.acabou:
            p = m.perceber()
            acao = sabio.decidir(p)
            situacao = Situacao(p.periodo, p.chao_molhado, m.ultima_fruta)
            assert acao != "dormir_rio"
            if acao.startswith("comer_"):
                assert not r.fruta_faz_mal(acao.removeprefix("comer_"), situacao)
            m.agir(acao)


def test_criterio_de_vida_usa_80_e_20_com_limites_inclusos():
    def r(sabio, acaso):
        m = lambda n: {"vidas": 1000, "chegaram_ao_fim": n}
        return {"sabio": m(sabio), "acaso": m(acaso)}
    assert falhas_de_vida(r(800, 200)) == []
    assert len(falhas_de_vida(r(799, 201))) == 2
