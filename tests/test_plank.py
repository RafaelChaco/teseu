"""O Plank ligado ao Teseu, com respostas gravadas ou falsas: nenhuma IA é consultada."""

import json
import threading

import pytest

from mundo.mundo import Mundo
from mundo.prova import MUNDOS
from organismo.cerebro import Contador
from organismo.partes import ORDEM
from organismo.piloto import viver
from organismo.prova_nova import MODELO, restaurar
from organismo.salvos import carregar, comparar, salvar
from organismo.teseu import Teseu
from organismo.variacao import UMA_COPIA, perda_no_diario, rodar
from organismo.vidas import RESULTADOS
from plank import ler, trocar
from tests.test_organismo import CerebroFalso


def chave(parte, onde):
    return parte, *(onde.get(k) for k in ("fase", "vez", "vida", "turno", "pergunta"))


@pytest.mark.parametrize("nome", ["etapa2_repeticao_b", "etapa2_completo_j"])
def test_salvar_e_carregar_no_meio_nao_muda_nada(nome, tmp_path):
    """Refaz as 5 vidas e as 3 provas com as respostas gravadas, salvando e carregando depois de
    cada vida. Cada entrada precisa ser igual à original, letra por letra."""
    linhas = (RESULTADOS / nome / "conversas.jsonl").read_text().splitlines()
    gravadas = {chave(c["parte"], c): c for c in map(json.loads, linhas)
                if c["fase"] != "prova_sem_memoria"}
    antigo = json.loads((RESULTADOS / nome / "resumo.json").read_text())
    agora = threading.local()

    def cerebro(_, entrada):
        c = gravadas.pop(agora.chave)
        assert entrada == c["entrada"]
        return c["saida"], {}

    def lembrar_a_chave(teseu):
        original = teseu._consultar

        def consultar(parte, situacao, memorias, onde):
            agora.chave = chave(parte, onde)
            return original(parte, situacao, memorias, onde)
        teseu._consultar = consultar
        return teseu

    t = lembrar_a_chave(Teseu(cerebro, Contador(700), 0, com_diario=True,
                              diario_completo=antigo.get("diario_completo", False)))
    for v in antigo["vidas"]:
        m, t.semente = Mundo(v["semente"], MUNDOS[antigo["mundo"]]), v["semente"]
        turnos = viver(t, m, 0, {"vida": v["vida"]})
        assert json.loads(json.dumps(turnos)) == v["turnos"]
        t.saber_do_fim(m.perceber(), m.chegou_ao_fim, {"fase": "fim", "vida": v["vida"]})
        salvar(t, tmp_path / f"{v['vida']}.json", v["vida"])
        t = lembrar_a_chave(carregar(ler(tmp_path / f"{v['vida']}.json"), cerebro, t.contador))
    for vez, prova in enumerate(antigo["provas_depois"], 1):
        assert t.fazer_prova({"fase": "prova_depois", "vez": vez}) == prova["respostas"]
    assert not gravadas  # todas as consultas gravadas foram usadas


def estado_de_b(tmp_path):
    t, _ = restaurar("etapa2_repeticao_b", None, None, None)
    return salvar(t, tmp_path / "b.json", 5)


def test_trocar_apaga_so_uma_parte(tmp_path):
    antes = estado_de_b(tmp_path)
    copia = json.dumps(antes)
    novo = trocar(antes, "critica")
    assert json.dumps(antes) == copia and ler(tmp_path / "b.json") == antes
    for n in ORDEM:
        igual = (novo["memorias"][n], novo["diarios"][n]) == (antes["memorias"][n],
                                                              antes["diarios"][n])
        assert igual == (n != "critica")
    assert (novo["memorias"]["critica"], novo["diarios"]["critica"]) == ("", [])
    assert novo["trocas"] == [{"parte": "critica", "depois_da_vida": 5}]
    c = CerebroFalso()
    carregar(novo, c, Contador(5)).decidir(Mundo(900000).perceber(), {})
    vazias = {n for n, e in c.recebido if e.startswith("Sua memória:\n(vazia)\n\nSeu diário:\n(vazio)")}
    assert vazias == {"critica"}
    with pytest.raises(ValueError):
        trocar(antes, "cauda")


def test_salvar_nao_apaga_e_carregar_nao_mistura(tmp_path):
    estado = estado_de_b(tmp_path)
    with pytest.raises(FileExistsError):
        estado_de_b(tmp_path)
    a, b = (carregar(estado, CerebroFalso(), Contador(1000)) for _ in range(2))
    viver(a, Mundo(900000), 0, {"vida": 6})
    assert b.memorias == estado["memorias"] and b.diarios == estado["diarios"] != a.diarios
    with pytest.raises(ValueError):
        carregar({**estado, "instrucoes": {}}, None, None)


SALVOS = [p for p in sorted(RESULTADOS.rglob("*.json")) if p.read_text().startswith(
    '{\n  "vidas_vividas"')]


def test_os_teseus_salvos_abrem_e_dao_o_mesmo_arquivo(tmp_path):
    """Os 36 Teseus do experimento, abertos e salvos de novo, letra por letra."""
    assert len(SALVOS) == 36
    for i, original in enumerate(SALVOS):
        estado = ler(original)
        novo = tmp_path / f"{i}.json"
        salvar(carregar(estado, None, None), novo, estado["vidas_vividas"], estado["trocas"])
        assert novo.read_bytes() == original.read_bytes(), original


def test_comparar_acha_a_primeira_decisao_diferente():
    def vida(*acoes):
        m, turnos = Mundo(900000), []
        for acao in acoes:
            p, ultima = m.perceber(), m.ultima_fruta
            turnos.append({"turno": m.turno, "dia": p.dia, "periodo": p.periodo, "frutas": p.frutas,
                           "chao_molhado": p.chao_molhado, "ultima_fruta": ultima, "sede": p.sede,
                           "energia_antes": p.energia, "acao": acao})
            m.agir(acao)
        return turnos
    a, b = vida("esperar", "beber", "dormir_rio"), vida("esperar", "esperar", "dormir_rio")
    r = comparar(a, b)
    assert (r["turno"], r["acoes"]) == (1, ["beber", "esperar"])
    assert comparar(a, a)["turno"] is None and comparar(a, a)["iguais_ate_ali"] == 3
    outro = [{**a[0], "energia_antes": 1}]
    with pytest.raises(ValueError):
        comparar(a, outro)


def test_variacao_inteira_e_no_limite(tmp_path):
    # O cérebro falso é sempre igual, então as três cópias vivem a mesma vida.
    r = rodar(CerebroFalso(modelo=MODELO), tmp_path / "v", "etapa2_repeticao_b")
    assert r["interrompido"] is None and len(r["copias"]) == 3 and r["consultas"] <= 430
    assert len(r["pares"]) == 3
    assert ler(tmp_path / "v" / "salvo.json")["vidas_vividas"] == 5
    linhas = (tmp_path / "v" / "conversas.jsonl").read_text().splitlines()
    vida = [c for c in map(json.loads, linhas) if c["fase"] == "vida" and c["turno"] == 0]
    for n in ORDEM[:2]:  # as três cópias começam iguais
        assert len({c["entrada"] for c in vida if c["parte"] == n}) == 1
    r = rodar(CerebroFalso(modelo=MODELO), tmp_path / "w", "etapa2_repeticao_b", limite=UMA_COPIA)
    assert len(r["copias"]) == 1 and r["copias_que_nao_couberam"] == 2 and r["pares"] == []


def test_variacao_continua_sem_refazer_copia_completa(tmp_path):
    falso, pasta = CerebroFalso(modelo=MODELO), tmp_path / "v"
    uma = rodar(falso, tmp_path / "u", "etapa2_repeticao_b", copias=1)["consultas"]
    falso.recebido.clear()

    def cai(texto, entrada):
        if len(falso.recebido) >= 2 * uma - 3:  # na prova da 2ª cópia, que já foi salva
            raise RuntimeError("queda")
        return falso(texto, entrada)
    r = rodar(cai, pasta, "etapa2_repeticao_b")
    assert "queda" in r["interrompido"] and len(r["copias"]) == 1
    primeira, gastas = r["copias"][0], r["consultas"]
    r = rodar(CerebroFalso(modelo=MODELO), pasta, "etapa2_repeticao_b", continuar=True)
    assert r["interrompido"] is None and r["copias"][0] == json.loads(json.dumps(primeira))
    assert [c["copia"] for c in r["copias"]] == [1, 3, 4] and len(r["pares"]) == 3
    assert r["consultas"] == gastas + 2 * uma <= 430
    assert all(isinstance(c["perda_da_azul_no_diario"], bool) for c in r["copias"])


def test_perda_no_diario():
    b, _ = restaurar("etapa2_repeticao_b", None, None, None)
    c, _ = restaurar("etapa2_repeticao_c", None, None, None)
    assert perda_no_diario(b) and not perda_no_diario(c)
