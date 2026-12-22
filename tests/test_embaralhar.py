"""Testes do mundo normal, do embaralhamento e da trava do plano, com respostas falsas."""

import json

import pytest

from mundo.mundo import Mundo
from mundo.prova import INVERTIDO
from organismo.cerebro import Contador
from organismo.embaralhar import TeseuEmbaralhado
from organismo.partes import ORDEM
from organismo.piloto import viver
from organismo.vidas import LIMITE, conferir_plano, rodar
from tests.test_organismo import CerebroFalso

VAZIAS = dict.fromkeys(ORDEM, "")


class Numerado(CerebroFalso):
    """Cada fala tem um número único, para saber de que turno ela veio."""

    def __call__(self, texto_fixo, entrada):
        texto, medidas = super().__call__(texto_fixo, entrada)
        parte = self.recebido[-1][0]
        vez = sum(n == parte for n, _ in self.recebido)
        return json.dumps({**json.loads(texto), "mensagem": f"<{parte} {vez}>"}), medidas


def viver_embaralhado():
    c = Numerado(acao="esperar")
    t = TeseuEmbaralhado(c, Contador(10000), 900000, com_diario=True)
    turnos = viver(t, Mundo(900000, INVERTIDO), 0, {"vida": 1})
    return t, len(turnos), {p: [e for n, e in c.recebido if n == p] for p in ORDEM}


def conversa(entrada):
    return entrada.rsplit("\n\n", 2)[-2]  # sem a memória, o diário e as ações possíveis


def test_so_planejamento_e_critica_sao_embaralhados():
    _, turnos, ouviu = viver_embaralhado()
    assert turnos > 4
    for i in range(turnos):
        falas = conversa(ouviu["acao"][i])
        assert f"visao: <visao {i + 1}>" in falas and f"corpo: <corpo {i + 1}>" in falas
        assert f"<planejamento {i + 1}>" not in falas and f"<critica {i + 1}>" not in falas
        assert f"<planejamento {i + 1}>" not in conversa(ouviu["critica"][i])
        if i:  # chega uma mensagem antiga da mesma parte
            assert "\nplanejamento: proponho" in falas and "\ncritica: <critica " in falas
        else:
            assert "planejamento:" not in falas and "critica:" not in falas


def test_critica_e_acao_ouvem_a_mesma_proposta_antiga():
    _, turnos, ouviu = viver_embaralhado()
    for i in range(1, turnos):
        def proposta(parte):
            return [x for x in conversa(ouviu[parte][i]).splitlines() if x.startswith("plan")]
        assert proposta("critica") == proposta("acao") != []


def test_o_diario_do_embaralhado_so_tem_visao_e_corpo_verdadeiros():
    t, turnos, _ = viver_embaralhado()
    for i, linha in enumerate(t.diarios["acao"]):
        assert f"<visao {i + 1}>" in linha and f"<corpo {i + 1}>" in linha
        assert "planejamento" not in linha and "critica" not in linha


def test_experimento_embaralhado(tmp_path):
    pasta = tmp_path / "e"
    r = rodar(Numerado(), pasta, VAZIAS, (900001, 900002), com_diario=True, provas_antes=0,
              primeira_vida=1, embaralhar=True)
    assert r["interrompido"] is None and r["embaralhado"]
    assert [len(r[x]) for x in ("provas_sem_memoria", "provas_depois", "provas_limpas")] == [0, 3, 3]
    todas = [json.loads(x) for x in (pasta / "conversas.jsonl").read_text().splitlines()]
    da_vida = {c["saida"].split('"mensagem": "')[1].split('"')[0] for c in todas
               if c["fase"] == "vida" and c["parte"] == "critica"}
    for c in todas:
        if c["parte"] != "acao" or not c["fase"].startswith("prova"):
            continue
        ouvida = c["entrada"].rsplit("\ncritica: ", 1)[1].split("\n")[0]
        assert (ouvida in da_vida) == (c["fase"] == "prova_depois")


def test_o_pior_caso_embaralhado_cabe_no_limite(tmp_path, monkeypatch):
    from mundo.mundo import Config
    sem_custo = Config(custo_do_turno=0, perda_sede=0, perda_agua=0)
    monkeypatch.setattr("organismo.vidas.Mundo", lambda s, regras: Mundo(s, regras, sem_custo))
    r = rodar(CerebroFalso(acao="esperar"), tmp_path / "e", VAZIAS, range(900001, 900006),
              com_diario=True, provas_antes=0, primeira_vida=1, embaralhar=True)
    assert r["interrompido"] is None and r["consultas"] <= LIMITE
    assert len(r["provas_limpas"]) == 3 and r["vidas"][-1]["cortada_pelo_limite"]


def test_mundo_normal(tmp_path):
    r = rodar(CerebroFalso(acao="beber"), tmp_path / "n", VAZIAS, (900001,), com_diario=True,
              provas_antes=1, primeira_vida=1, nome_do_mundo="normal")
    de_dia = [t["variacao"] for t in r["vidas"][0]["turnos"] if t["acao"] == "beber"]
    assert r["mundo"] == "normal" and set(de_dia) == {-11}


def test_para_se_o_plano_ficar_apertado(tmp_path):
    aviso = {"unifiedWindows": {"five_hour": {"utilization": 0.81}}}
    r = rodar(CerebroFalso(limite_do_plano=aviso), tmp_path / "p", VAZIAS, (900001,))
    assert "PlanoApertado" in r["interrompido"] and r["consultas"] <= 4
    assert (tmp_path / "p" / "resumo.json").exists()
    conferir_plano(None)
    conferir_plano({"unifiedWindows": {"five_hour": {"utilization": 0.5}}})
    conferir_plano({"unifiedWindows": {"seven_day": {"utilization": 0.35}}})
    with pytest.raises(Exception, match="seven_day"):  # o pedido foi parar se passar de 35%
        conferir_plano({"unifiedWindows": {"seven_day": {"utilization": 0.36}}})


def test_embaralhado_com_diario_completo(tmp_path):
    r = rodar(Numerado(acao="esperar"), tmp_path / "ec", VAZIAS, range(900001, 900006),
              com_diario=True, provas_antes=0, primeira_vida=1, embaralhar=True,
              diario_completo=True)
    assert r["interrompido"] is None and r["embaralhado"] and r["diario_completo"]
    todas = [json.loads(x) for x in (tmp_path / "ec" / "conversas.jsonl").read_text().splitlines()]
    total = sum(len(v["turnos"]) for v in r["vidas"])
    assert total > 21
    for c in todas:
        if c["fase"].startswith("prova"):  # as duas provas leem o diário inteiro
            assert c["entrada"].count("\n- Vida ") == total
    acoes = [c for c in todas if c["fase"] == "vida" and c["parte"] == "acao"]
    for c in acoes[1:]:  # e o plano verdadeiro do turno não chega
        falas = conversa(c["entrada"])
        turno = int(falas.split("<visao ")[1].split(">")[0])  # a visão é sempre a verdadeira
        ouvidas = [int(falas.split(f"<{p} ")[1].split(">")[0]) for p in ("planejamento", "critica")]
        assert max(ouvidas) < turno
