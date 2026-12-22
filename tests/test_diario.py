"""Testes do diário, com respostas falsas: nenhum deles consulta uma IA."""

import json
from pathlib import Path

from mundo.mundo import Config, Mundo
from mundo.prova import INVERTIDO
from organismo.cerebro import Contador
from organismo.partes import DIARIO_MAXIMO, ORDEM, instrucoes
from organismo.piloto import viver
from organismo.teseu import Teseu
from organismo.vidas import LIMITE, SEMENTES_DO_DIARIO, ler_sementes, rodar
from tests.test_organismo import CerebroFalso

VAZIAS = dict.fromkeys(ORDEM, "")
ANTIGAS = Path(__file__).parent.parent / "resultados" / "etapa2_cinco_vidas" / "instrucoes.json"


def novo(cerebro=None):
    return Teseu(cerebro or CerebroFalso(), Contador(10000), 900000, com_diario=True)


def test_sem_diario_nada_muda():
    # As instruções sem diário são, letra por letra, as do teste anterior.
    assert {n: instrucoes(n) for n in ORDEM} == json.loads(ANTIGAS.read_text())
    c = CerebroFalso()
    Teseu(c, Contador(5), 1).decidir(Mundo(900000).perceber(), {})
    assert not any("diário" in e for _, e in c.recebido)


def test_com_diario_o_teseu_e_o_mesmo_do_primeiro_teste():
    # Se este teste falhar, uma nova rodada não é mais uma repetição de etapa2_diario.
    guardadas = json.loads((ANTIGAS.parent.parent / "etapa2_diario" / "instrucoes.json").read_text())
    assert {n: instrucoes(n, True) for n in ORDEM} == guardadas
    assert DIARIO_MAXIMO == 21


def test_ler_sementes():
    assert ler_sementes("3007-3011") == (3007, 3008, 3009, 3010, 3011)


def test_com_diario_as_instrucoes_so_mudam_na_frase_da_memoria():
    for n in ORDEM:
        com, sem = instrucoes(n, True), instrucoes(n)
        assert "a memória e o diário" in com and "única coisa" not in com
        assert com.split("Você leva duas")[0] == sem.split("A memória é a única")[0]
        assert com.split("O texto que")[1] == sem.split("O texto que")[1]


def test_cada_diario_tem_so_o_que_a_parte_percebeu():
    t, m = novo(), Mundo(900000, INVERTIDO)
    turnos = viver(t, m, 0, {"vida": 1})
    primeiro = {n: t.diarios[n][0] for n in ORDEM}
    fim = f"Ação: {turnos[0]['acao']}. A energia mudou {turnos[0]['variacao']:+d}."
    assert all(linha.startswith("- Vida 1, dia 1, manhã. ") and linha.endswith(fim)
               for linha in primeiro.values())
    assert "Chão molhado" in primeiro["visao"] and "Turnos sem beber" not in primeiro["visao"]
    assert "Turnos sem beber" in primeiro["corpo"] and "Chão" not in primeiro["corpo"]
    for n in ("planejamento", "critica", "acao"):
        assert "visao disse: fala da visao" in primeiro[n] and "Chão molhado" not in primeiro[n]


def test_o_diario_guarda_a_perda_que_matou():
    t, m = novo(CerebroFalso(acao="beber")), Mundo(900000, INVERTIDO)
    m.energia = 5
    viver(t, m, 0, {"vida": 1})
    assert all(d[-1].endswith("Ação: beber. A energia mudou -61.") for d in t.diarios.values())


def test_o_diario_tem_tamanho_maximo_e_passa_de_vida():
    t = novo(CerebroFalso(acao="esperar"))
    for vida in range(1, 7):
        viver(t, Mundo(900000 + vida, INVERTIDO), 0, {"vida": vida})
    assert {len(d) for d in t.diarios.values()} == {DIARIO_MAXIMO}
    assert "Vida 6" in t.diarios["acao"][-1] and "Vida 1," not in t.diarios["acao"][0]
    assert "Vida 5" in " ".join(t.diarios["acao"])


def test_nenhum_texto_com_diario_entrega_as_regras():
    c = CerebroFalso()
    t = novo(c)
    viver(t, Mundo(900000, INVERTIDO), 0, {"vida": 1})
    t.fazer_prova({})
    textos = [instrucoes(n, True) for n in ORDEM] + [e for _, e in c.recebido]
    for proibida in ("invertid", "normal", "faz mal", "seguidas", "depois da chuva", "secret",
                     "gabarito", "prova", "teseu", "3 turnos anteriores"):
        assert not any(proibida in x.lower() for x in textos), proibida


def test_experimento_com_diario(tmp_path):
    pasta = tmp_path / "d"
    r = rodar(CerebroFalso(), pasta, VAZIAS, (900001, 900002), com_diario=True, provas_antes=3,
              primeira_vida=1)
    assert r["interrompido"] is None and r["com_diario"]
    assert [v["vida"] for v in r["vidas"]] == [1, 2]
    assert (len(r["provas_sem_memoria"]), len(r["provas_depois"])) == (3, 3)
    todas = [json.loads(x) for x in (pasta / "conversas.jsonl").read_text().splitlines()]
    antes = [c for c in todas if c["fase"] == "prova_sem_memoria"]
    assert len(antes) == 90
    assert all("(vazia)" in c["entrada"] and "(vazio)" in c["entrada"] for c in antes)
    # Na prova do fim, cada parte vê a memória e o diário do fim da última vida, sem mudança.
    depois = [c for c in todas if c["fase"] == "prova_depois"]
    assert len(depois) == 90
    for c in depois:
        memoria, diario = ((pasta / x / "depois_da_vida_2" / f"{c['parte']}.md").read_text()
                           .removesuffix("\n") for x in ("memorias", "diarios"))
        assert c["entrada"].startswith(f"Sua memória:\n{memoria}\n\nSeu diário:\n{diario}\n\n")


def test_o_limite_vale_com_diario_mesmo_se_ele_viver_tudo(tmp_path, monkeypatch):
    sem_custo = Config(custo_do_turno=0, perda_sede=0, perda_agua=0)  # ninguém morre
    monkeypatch.setattr("organismo.vidas.Mundo", lambda s, regras: Mundo(s, regras, sem_custo))
    r = rodar(CerebroFalso(acao="esperar"), tmp_path / "d", VAZIAS, SEMENTES_DO_DIARIO,
              com_diario=True, provas_antes=3, primeira_vida=1)
    assert r["interrompido"] is None and r["consultas"] <= LIMITE
    assert len(r["provas_depois"]) == 3 and r["vidas"][-1]["cortada_pelo_limite"]
