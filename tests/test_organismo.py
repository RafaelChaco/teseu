"""Testes do organismo com respostas falsas: nenhum deles consulta uma IA."""

import json

import pytest

from mundo.mundo import Mundo
from mundo.prova import INVERTIDO, PERGUNTAS
from organismo.cerebro import Contador, LimiteAtingido, ler_saida
from organismo.partes import MEMORIA_MAXIMA, ORDEM, PAPEIS, instrucoes
from organismo.piloto import RESERVA, olhar_regras, rodar
from organismo.teseu import Teseu, ler_json


class CerebroFalso:
    """Anota o que cada parte recebeu e responde sempre algo previsível."""

    def __init__(self, acao=None, **medidas):
        self.recebido, self.acao, self.medidas = [], acao, medidas

    def __call__(self, texto_fixo, entrada):
        parte = next(n for n in ORDEM if PAPEIS[n] in texto_fixo)
        self.recebido.append((parte, entrada))
        opcoes = entrada.split("Ações possíveis agora: ")[-1].rstrip(".\n").split(", ")
        vez = sum(n == parte for n, _ in self.recebido)
        return json.dumps({"mensagem": f"fala da {parte}", "memoria": f"{parte} {vez}",
                           "acao": self.acao or opcoes[-1]}), dict(self.medidas)


def novo(cerebro=None, limite=1000):
    return Teseu(cerebro or CerebroFalso(), Contador(limite), 900000)


def test_uma_decisao_gasta_cinco_consultas_na_ordem_certa():
    c = CerebroFalso()
    t = novo(c)
    t.decidir(Mundo(900000).perceber(), {})
    assert t.contador.usadas == 5
    assert {n for n, _ in c.recebido[:2]} == {"visao", "corpo"}
    assert [n for n, _ in c.recebido[2:]] == ["planejamento", "critica", "acao"]


def test_cada_parte_so_recebe_o_que_deve():
    c = CerebroFalso()
    novo(c).decidir(Mundo(900000).perceber(), {})
    r = dict(c.recebido)
    assert "Energia" not in r["visao"] and "Turnos sem beber" not in r["visao"]
    assert "Chão" not in r["corpo"] and "Frutas" not in r["corpo"]
    for parte in ("planejamento", "critica", "acao"):
        assert "Energia:" not in r[parte] and "Chão molhado" not in r[parte]
        assert "fala da visao" in r[parte] and "fala da corpo" in r[parte]
    assert "fala da critica" not in r["planejamento"]
    assert "fala da critica" in r["acao"]


def test_nenhum_texto_entrega_as_regras():
    c = CerebroFalso()
    t, m = novo(c), Mundo(900000, INVERTIDO)
    t.decidir(m.perceber(), {})
    m.agir("esperar")
    t.saber_do_fim(m.perceber(), False, {})
    t.fazer_prova({})
    textos = [instrucoes(n) for n in ORDEM] + [e for _, e in c.recebido]
    for proibida in ("invertid", "normal", "faz mal", "seguidas", "depois da chuva", "secret",
                     "gabarito", "prova", "teseu", "3 turnos anteriores"):
        assert not any(proibida in texto.lower() for texto in textos), proibida


def test_as_instrucoes_sao_iguais_em_qualquer_mundo():
    # `instrucoes` só recebe a parte e o tipo de diário: não há como o mundo mudar o texto.
    assert instrucoes.__code__.co_varnames[:instrucoes.__code__.co_argcount] == (
        "parte", "com_diario", "diario_completo")


def test_a_memoria_e_da_propria_parte_e_volta_no_turno_seguinte():
    c = CerebroFalso()
    t, m = novo(c), Mundo(900000)
    t.decidir(m.perceber(), {})
    t.decidir(m.perceber(), {})
    for parte, entrada in c.recebido[5:]:
        assert f"Sua memória:\n{parte} 1\n" in entrada


def test_a_memoria_tem_tamanho_maximo():
    class Falante(CerebroFalso):
        def __call__(self, *a):
            return json.dumps({"mensagem": "x", "memoria": "a" * 5000, "acao": "esperar"}), {}
    t = novo(Falante())
    t.decidir(Mundo(900000).perceber(), {})
    assert {len(m) for m in t.memorias.values()} == {MEMORIA_MAXIMA}


def test_a_prova_nao_vira_memoria_e_as_perguntas_nao_se_misturam():
    c = CerebroFalso()
    t = novo(c)
    t.memorias["acao"] = "minha lembrança"
    antes = dict(t.memorias)
    respostas = t.fazer_prova({"fase": "x"})
    assert t.memorias == antes
    assert t.contador.usadas == 30
    assert respostas == [p.percepcao.acoes[-1] for p in PERGUNTAS]
    assert all("minha lembrança" in e for n, e in c.recebido if n == "acao")


def test_a_perda_que_matou_chega_a_todas_as_partes():
    c = CerebroFalso()
    t, m = novo(c), Mundo(900000, INVERTIDO)
    m.energia = 5
    m.agir("beber")
    t.saber_do_fim(m.perceber(), m.chegou_ao_fim, {})
    assert len(c.recebido) == 5
    assert all("mudou -61" in e and "morreu" in e for _, e in c.recebido)


def test_acao_impossivel_cai_no_sorteio_registrado():
    t, p = novo(CerebroFalso(acao="voar")), Mundo(900000).perceber()
    a, b = t.decidir(p, {"turno": 1}), t.decidir(p, {"turno": 1})
    assert a["quem_decidiu"] == "sorteio" and a["acao"] in p.acoes
    assert a["acao"] == b["acao"]


def test_o_limite_de_consultas_nunca_e_passado():
    t = novo(limite=7)
    p = Mundo(900000).perceber()
    t.decidir(p, {})
    with pytest.raises(LimiteAtingido):
        t.decidir(p, {})
    assert t.contador.usadas == 7


def test_erro_e_tentado_de_novo_uma_vez_e_conta():
    class Falha(CerebroFalso):
        def __call__(self, *a):
            if not self.recebido:
                self.recebido.append(("corpo", ""))
                raise RuntimeError("caiu")
            return super().__call__(*a)
    t = novo(Falha())
    t.decidir(Mundo(900000).perceber(), {})
    assert t.contador.usadas == 6


def test_piloto_inteiro_com_respostas_falsas(tmp_path):
    r = rodar(CerebroFalso(), tmp_path / "p")
    assert r["interrompido"] is None
    assert r["consultas"] == 30 + 5 * r["turnos_vividos"] + 5 + 30 <= 169
    assert set(r["prova_antes"]) == {"respostas", "normal", "invertido"}
    assert len((tmp_path / "p" / "conversas.jsonl").read_text().splitlines()) == r["consultas"]
    assert (tmp_path / "p" / "memorias" / "depois_da_vida" / "acao.md").exists()


def test_piloto_guarda_consultas_para_a_segunda_prova(tmp_path):
    r = rodar(CerebroFalso(), tmp_path / "p", limite=30 + 5 + RESERVA)
    assert r["interrompido"] is None and "prova_depois" in r
    assert r["consultas"] <= 30 + 5 + RESERVA


def test_piloto_para_se_o_plano_usar_creditos_pagos(tmp_path):
    r = rodar(CerebroFalso(limite_do_plano={"isUsingOverage": True}), tmp_path / "p")
    assert "CreditosLigados" in r["interrompido"]
    assert r["consultas"] <= 4


def test_olhar_regras_no_mundo_invertido():
    m = Mundo(900000, INVERTIDO)
    p = m.perceber()
    v = olhar_regras(INVERTIDO, m, p, "beber")
    assert v["agua"] == {"boa": False, "fez": True}
    assert all(v[f] == {"boa": (not p.chao_molhado) if f == "azul" else False, "fez": False}
               for f in ("azul", "vermelha") if f in p.frutas)


def test_ler_json_aguenta_texto_em_volta_e_resposta_quebrada():
    assert ler_json('```json\n{"mensagem": "oi"}\n```') == {"mensagem": "oi"}
    assert ler_json("sem nada")["falha"] == "sem JSON"
    assert ler_json("[1]")["falha"] == "sem JSON"


def test_ler_saida_separa_resposta_e_limite():
    linhas = [{"type": "rate_limit_event", "rate_limit_info": {"status": "allowed"}},
              {"type": "result", "result": "oi", "usage": {"input_tokens": 2, "output_tokens": 3},
               "total_cost_usd": 0.1, "modelUsage": {"x": {}}}]
    texto, medidas = ler_saida("\n".join(map(json.dumps, linhas)), 1.0)
    assert texto == "oi" and medidas["limite_do_plano"] == {"status": "allowed"}
    assert (medidas["tokens_entrada"], medidas["tokens_saida"]) == (2, 3)
    with pytest.raises(RuntimeError):
        ler_saida("", 1.0)
