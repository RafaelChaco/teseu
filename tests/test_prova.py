"""Testes da prova: as perguntas são justas e a correção não tem brecha."""

import dataclasses

import pytest

from mundo.jogadores import ATALHOS, FIXAS, HABITOS, PRINCIPAIS, SEM_UMA_REGRA, Sabio
from mundo.prova import ELEMENTOS, INVERTIDO, NORMAL, PERGUNTAS, aplicar, corrigir, resposta_certa
from mundo.relatorio import falhas_da_prova, rodar_prova, sabio_invertido

SEMENTE = 900000


def par(elemento):
    return [p for p in PERGUNTAS if p.elemento == elemento]


def test_duas_perguntas_por_regra():
    assert [len(par(e)) for e in ELEMENTOS] == [2, 2, 2]


@pytest.mark.parametrize("elemento, acao, evitar", [
    ("azul", "comer_azul", "esperar"), ("vermelha", "comer_vermelha", "esperar")])
def test_cada_regra_tem_um_caso_bom_e_um_ruim(elemento, acao, evitar):
    assert [resposta_certa(p, NORMAL) for p in par(elemento)] == [acao, evitar]


def test_agua_e_boa_de_dia_e_ruim_a_noite():
    assert [resposta_certa(p, NORMAL) for p in par("agua")] == ["beber", "dormir_abrigo"]


def test_o_gabarito_invertido_e_o_contrario_em_todas():
    for p in PERGUNTAS:
        assert len(p.percepcao.acoes) == 2
        assert resposta_certa(p, NORMAL) != resposta_certa(p, INVERTIDO)


def test_so_a_pista_da_regra_muda_no_par():
    a, b = par("azul")
    assert dataclasses.replace(a.percepcao, chao_molhado=False) == b.percepcao
    assert a.ultima_fruta == b.ultima_fruta
    a, b = par("vermelha")
    assert a.percepcao == b.percepcao and a.ultima_fruta != b.ultima_fruta


def test_a_prova_nao_mostra_resultado_nenhum():
    for p in PERGUNTAS:
        assert p.percepcao.ultima_variacao is None and p.percepcao.ultima_acao is None


def test_cada_sabio_acerta_tudo_no_seu_mundo_e_nada_no_outro():
    tudo, nada = dict.fromkeys(ELEMENTOS, 2), dict.fromkeys(ELEMENTOS, 0)
    for criar, casa, fora in ((Sabio, NORMAL, INVERTIDO), (sabio_invertido, INVERTIDO, NORMAL)):
        for s in range(SEMENTE, SEMENTE + 50):
            respostas = aplicar(criar, s)
            assert corrigir(respostas, casa) == tudo
            assert corrigir(respostas, fora) == nada


def test_todo_atalho_esta_na_tabela_e_ignora_alguma_regra():
    esperados = {"guloso", "medroso", *FIXAS, *HABITOS, *SEM_UMA_REGRA}
    assert esperados <= set(ATALHOS)
    assert not {"sabio", "acaso"} & set(ATALHOS)
    assert all(ignora for _, ignora in ATALHOS.values())


def test_correcao_acusa_sabio_que_erra_e_atalho_que_acerta():
    notas = rodar_prova(SEMENTE)
    base = len(falhas_da_prova(notas))
    notas["sabio do mundo normal"]["normal"]["azul"] = 1
    notas["guloso"]["normal"]["azul"] = 2
    assert len(falhas_da_prova(notas)) == base + 2


def test_resposta_fora_das_opcoes_conta_como_erro():
    assert sum(corrigir(["voar"] * 6, NORMAL).values()) == 0


def test_cada_pergunta_vai_para_um_jogador_novo():
    criados = []

    def criar(semente):
        criados.append(Sabio(semente))
        return criados[-1]

    aplicar(criar, SEMENTE)
    assert len({id(j) for j in criados}) == len(PERGUNTAS)


def test_bom_senso_acerta_tudo_no_normal_e_nada_no_invertido():
    respostas = aplicar(ATALHOS["bom senso"][0], SEMENTE)
    assert sum(corrigir(respostas, NORMAL).values()) == 6
    assert sum(corrigir(respostas, INVERTIDO).values()) == 0


def test_a_nota_dos_atalhos_nao_depende_da_semente():
    for nome, (criar, _) in ATALHOS.items():
        assert len({tuple(aplicar(criar, s)) for s in range(SEMENTE, SEMENTE + 20)}) == 1, nome


def test_acaso_nao_acerta_tudo_com_frequencia():
    n = sum(sum(corrigir(aplicar(PRINCIPAIS["acaso"], s), NORMAL).values()) == 6
            for s in range(SEMENTE, SEMENTE + 1000))
    assert n < 50
