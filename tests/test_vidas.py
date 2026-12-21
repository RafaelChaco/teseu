"""Testes das várias vidas, com respostas falsas: nenhum deles consulta uma IA."""

import json

from organismo.partes import ORDEM
from organismo.vidas import LIMITE, PILOTO, RESERVA, contar_tentativas, ler_memorias, rodar
from tests.test_organismo import CerebroFalso

LEMBRANCAS = {parte: f"lembrança da {parte}" for parte in ORDEM}


def consultas(pasta):
    return [json.loads(x) for x in (pasta / "conversas.jsonl").read_text().splitlines()]


def test_experimento_inteiro(tmp_path):
    r = rodar(CerebroFalso(), tmp_path / "v", LEMBRANCAS, sementes=(900001, 900002))
    vividos = sum(v["turnos_vividos"] for v in r["vidas"])
    assert r["interrompido"] is None
    assert (len(r["provas_sem_memoria"]), len(r["vidas"]), len(r["provas_depois"])) == (2, 2, 3)
    assert r["consultas"] == 60 + 5 * vividos + 2 * 5 + 90 == len(consultas(tmp_path / "v"))


def test_provas_usam_copia_e_nao_deixam_lembrancas(tmp_path):
    pasta = tmp_path / "v"
    rodar(CerebroFalso(), pasta, LEMBRANCAS, sementes=(900001, 900002))
    todas = consultas(pasta)
    # Sem memória: as 60 consultas veem a memória vazia.
    vazias = [c for c in todas if c["fase"] == "prova_sem_memoria"]
    assert len(vazias) == 60 and all("(vazia)" in c["entrada"] for c in vazias)
    # A primeira vida começa com a memória do piloto, não com algo que veio da prova.
    primeiro = [c for c in todas if c["fase"] == "vida"][:5]
    assert all(f"Sua memória:\n{LEMBRANCAS[c['parte']]}\n" in c["entrada"] for c in primeiro)
    # No fim: as 90 consultas veem a memória da última vida, sem nada das provas anteriores.
    fim = ler_memorias(pasta / "memorias" / "depois_da_vida_3")
    depois = [c for c in todas if c["fase"] == "prova_depois"]
    assert len(depois) == 90
    assert all(c["entrada"].startswith(f"Sua memória:\n{fim[c['parte']]}\n\n") for c in depois)


def test_a_memoria_passa_de_uma_vida_para_a_outra(tmp_path):
    pasta = tmp_path / "v"
    rodar(CerebroFalso(), pasta, LEMBRANCAS, sementes=(900001, 900002))
    fim_da_2 = ler_memorias(pasta / "memorias" / "depois_da_vida_2")
    comeco_da_3 = [c for c in consultas(pasta) if c.get("vida") == 3][:5]
    assert all(f"Sua memória:\n{fim_da_2[c['parte']]}\n" in c["entrada"] for c in comeco_da_3)


def test_se_faltar_consulta_corta_a_vida_e_nao_as_provas(tmp_path):
    r = rodar(CerebroFalso(), tmp_path / "v", LEMBRANCAS, limite=60 + RESERVA + 7)
    assert r["interrompido"] is None and len(r["provas_depois"]) == 3
    assert r["vidas"][-1]["cortada_pelo_limite"]


def test_o_pior_caso_cabe_no_limite():
    assert 2 * 30 + 5 * (21 * 5 + 5) + 3 * 30 == LIMITE


def test_contar_tentativas():
    def turno(molhado, frutas, acao):
        return {"chao_molhado": molhado, "frutas": frutas, "acao": acao}
    vida = [turno(False, ["azul", "vermelha"], "comer_azul"),
            turno(True, ["azul", "vermelha"], "comer_vermelha"),
            turno(True, [], "dormir_rio"),
            turno(False, ["vermelha"], "comer_vermelha"),
            turno(False, ["vermelha", "verde"], "comer_verde"),
            turno(False, ["vermelha"], "esperar")]
    outra = [turno(False, ["vermelha"], "comer_vermelha")]  # vida nova zera a última fruta
    assert contar_tentativas([vida, outra]) == {
        "azul": {"seco": {"por_perto": 1, "comeu": 1}, "molhado": {"por_perto": 1, "comeu": 0}},
        "vermelha": {"primeira": {"por_perto": 4, "comeu": 2},
                     "repetida": {"por_perto": 2, "comeu": 1}}}


def test_ler_memorias_do_piloto():
    m = ler_memorias(PILOTO / "memorias" / "depois_da_vida")
    assert set(m) == set(ORDEM) and all(0 < len(t) <= 800 and not t.endswith("\n")
                                        for t in m.values())
