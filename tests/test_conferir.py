"""A conferência aprova uma rodada certa e reprova dados adulterados."""

import json

import pytest

from organismo.conferir import MODELO, conferir
from organismo.partes import ORDEM
from organismo.vidas import rodar
from tests.test_embaralhar import Numerado

SEMENTES = range(900001, 900006)


class ComModelo(Numerado):
    def __call__(self, texto_fixo, entrada):
        texto, medidas = super().__call__(texto_fixo, entrada)
        return texto, {**medidas, "modelo": MODELO}


def fazer(pasta, embaralhar):
    rodar(ComModelo(acao="esperar"), pasta, dict.fromkeys(ORDEM, ""), SEMENTES, com_diario=True,
          provas_antes=0 if embaralhar else 3, primeira_vida=1, embaralhar=embaralhar,
          diario_completo=True)
    return pasta


def falhas(pasta, mundo="invertido", sementes=SEMENTES):
    return [item for item, certo in conferir(pasta, mundo, sementes).items() if not certo]


@pytest.mark.parametrize("embaralhar", [False, True])
def test_rodada_certa_passa(tmp_path, embaralhar):
    pasta = fazer(tmp_path / "x", embaralhar)
    assert falhas(pasta) == []
    assert falhas(pasta, "normal") == falhas(pasta, sementes=range(5)) == [
        "mundo e sementes certos"]


@pytest.mark.parametrize("embaralhar", [False, True])
def test_mensagem_trocada_reprova(tmp_path, embaralhar):
    pasta = fazer(tmp_path / "x", embaralhar)
    resumo = json.loads((pasta / "resumo.json").read_text())  # finge que era o outro tipo
    resumo["embaralhado"] = not embaralhar
    (pasta / "resumo.json").write_text(json.dumps(resumo))
    assert "mensagens entregues como combinado" in falhas(pasta)


def test_energia_e_lembranca_adulteradas_reprovam(tmp_path):
    pasta = fazer(tmp_path / "x", False)
    (pasta / "memorias" / "depois_da_vida_5" / "acao.md").write_text("outra coisa\n")
    resumo = json.loads((pasta / "resumo.json").read_text())
    resumo["vidas"][2]["turnos"][0]["energia_depois"] += 1
    (pasta / "resumo.json").write_text(json.dumps(resumo))
    assert falhas(pasta) == ["vidas batem com as sementes", "provas com as lembranças certas"]
