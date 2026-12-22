"""O diário que não esquece, com respostas falsas."""

import json

from mundo.mundo import Config, Mundo
from mundo.prova import NORMAL
from organismo.cerebro import Contador
from organismo.partes import ORDEM, instrucoes
from organismo.piloto import viver
from organismo.teseu import Teseu
from organismo.vidas import LIMITE, rodar
from tests.test_organismo import CerebroFalso

VAZIAS = dict.fromkeys(ORDEM, "")


def test_so_uma_frase_das_instrucoes_muda():
    for n in ORDEM:
        curto, completo = instrucoes(n, True), instrucoes(n, True, True)
        assert "últimas 21 ações" in curto and "últimas" not in completo
        assert completo == curto.replace("guarda as últimas 21 ações:",
                                         "guarda todas as ações de todas as suas vidas:")


def test_guarda_tudo_e_todas_as_partes_leem_tudo():
    c = CerebroFalso(acao="esperar")
    t = Teseu(c, Contador(10000), 900000, com_diario=True, diario_completo=True)
    turnos = sum(len(viver(t, Mundo(900000 + v, NORMAL), 0, {"vida": v})) for v in range(1, 6))
    assert turnos > 21 and {len(d) for d in t.diarios.values()} == {turnos}
    ultimas = dict(c.recebido[-5:])
    for n in ORDEM:  # a última entrada tem todas as linhas, menos a do próprio turno
        assert ultimas[n].count("\n- Vida ") == turnos - 1 and "- Vida 1, dia 1, manhã" in ultimas[n]


def test_as_linhas_sao_iguais_as_do_diario_curto():
    def diarios(completo):
        t = Teseu(CerebroFalso(acao="esperar"), Contador(10000), 900000, com_diario=True,
                  diario_completo=completo)
        for v in range(1, 6):
            viver(t, Mundo(900000 + v, NORMAL), 0, {"vida": v})
        return t.diarios
    curto, completo = diarios(False), diarios(True)
    assert all(completo[n][-21:] == curto[n] for n in ORDEM)


def test_experimento_no_pior_caso(tmp_path, monkeypatch):
    sem_custo = Config(custo_do_turno=0, perda_sede=0, perda_agua=0)
    monkeypatch.setattr("organismo.vidas.Mundo", lambda s, regras: Mundo(s, regras, sem_custo))
    pasta = tmp_path / "x"
    r = rodar(CerebroFalso(acao="esperar"), pasta, VAZIAS, range(900001, 900006), com_diario=True,
              provas_antes=3, primeira_vida=1, nome_do_mundo="normal", diario_completo=True)
    assert r["interrompido"] is None and r["diario_completo"] and r["consultas"] <= LIMITE
    todas = [json.loads(x) for x in (pasta / "conversas.jsonl").read_text().splitlines()]
    assert all("Seu diário:\n(vazio)" in c["entrada"] for c in todas
               if c["fase"] == "prova_sem_memoria")
    linhas = {c["entrada"].count("\n- Vida ") for c in todas if c["fase"] == "prova_depois"}
    assert linhas == {sum(len(v["turnos"]) for v in r["vidas"])}  # a prova lê tudo
    escritas = (pasta / "instrucoes.json").read_text()
    assert "todas as ações" in escritas and "últimas 21" not in escritas


def test_esquecidos_acha_as_frases_do_teseu_e():
    from organismo.esquecidos import frases, o_que_fez
    from organismo.vidas import RESULTADOS
    pasta = RESULTADOS / "etapa2_normal_e"
    acao = (pasta / "memorias" / "depois_da_vida_5" / "acao.md").read_text()
    assert frases(acao) == ["Azul nunca testada: principal aposta"]
    assert frases("Azul: -31 (testada). Vermelha dá +24.") == []
    vidas = json.loads((pasta / "resumo.json").read_text())["vidas"]
    assert o_que_fez(vidas)["comer_azul no seco"] == 1
