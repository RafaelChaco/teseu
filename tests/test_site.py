"""O site só pode dizer o que está gravado. Nenhum teste aqui usa IA."""

import importlib.util
import json
import re
from pathlib import Path

import pytest

SITE = Path(__file__).resolve().parent.parent / "site"
_ficha = importlib.util.spec_from_file_location("gerar_site", SITE / "gerar.py")
gerar = importlib.util.module_from_spec(_ficha)
_ficha.loader.exec_module(gerar)


@pytest.fixture(scope="module")
def pagina() -> str:
    return (SITE / "index.html").read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def dados(pagina) -> dict:
    return json.loads(re.search(r'<script id="dados"[^>]*>(.*?)</script>', pagina, re.S).group(1))


@pytest.fixture(scope="module")
def texto() -> str:
    """O que a página escreve por conta própria: o modelo e os comentários dos turnos."""
    return ((SITE / "modelo.html").read_text(encoding="utf-8")
            + (SITE / "roteiro.js").read_text(encoding="utf-8"))


def test_index_esta_em_dia(pagina):
    assert pagina == gerar.montar(), "rode python3 site/gerar.py"


def test_falas_sao_as_gravadas(dados):
    for nome, lados in gerar.PARES.items():
        for lado, partida in zip(lados, dados["pares"][nome], strict=True):
            filtro = {k: v for k, v in lado.items() if k != "pasta"}
            gravadas = {(c["turno"], c["parte"]): c["saida"] for c in gerar.conversas(lado["pasta"])
                        if c["fase"] == "vida" and all(c.get(k) == v for k, v in filtro.items())}
            assert len(gravadas) == 5 * len(partida)
            for i, turno in enumerate(partida):
                for parte, fala in turno["falas"].items():
                    assert json.dumps(fala, ensure_ascii=False)[1:-1] in gravadas[i, parte]


def test_trecho_da_memoria_nao_inventa(dados):
    for lados in dados["pares"].values():
        for turno in (t for partida in lados for t in partida):
            for pedaco in turno["trecho"].split(gerar.CORTE):
                assert pedaco.strip() in turno["memoria"]


def test_chuva_e_chao_batem_com_o_mundo(dados):
    from mundo.mundo import Mundo
    for nome, sementes in {"aprende": (3013, 3014), "troca": (3037, 3037),
                           "esquece": (3041, 3041)}.items():
        for semente, partida in zip(sementes, dados["pares"][nome], strict=True):
            mundo = Mundo(semente, gerar_regras())
            for t in partida:
                p = mundo.perceber()
                assert (p.chovendo, p.chao_molhado, list(p.frutas), p.energia) == (
                    t["chuva"], t["molhado"], t["frutas"], t["antes"])
                assert mundo.agir(t["acao"]) == t["variacao"]


def gerar_regras():
    from mundo.regras import Regras
    return Regras("so_no_seco", "so_depois_de_vermelha", "custa_de_dia")


def test_citacao_inventada_para_o_programa():
    fonte = "etapa4_sem_troca|3|8|13|acao|memoria"
    with pytest.raises(SystemExit):
        gerar.conferir_citacoes(f'<q data-fonte="{fonte}">[…] a azul é uma delícia […]</q>')
    with pytest.raises(SystemExit):  # corte sem o […]
        gerar.conferir_citacoes(f'<q data-fonte="{fonte}">NUNCA testada</q>')


def test_numeros_da_primeira_descoberta(dados, texto):
    antes, depois = (sum(linha[i] for linha in dados["cinco"]) for i in (1, 2))
    assert (antes, depois) == (3, 11)
    assert "3 de 15" in texto and "11 de 15" in texto


def test_ninguem_viveu_mais_que_o_habito(texto):
    medias = {nome: sum(v["turnos"] if isinstance(v["turnos"], int) else len(v["turnos"])
                        for v in gerar.resumo(pasta)["vidas"]) / 5
              for nome, pasta in gerar.CINCO.items()}
    assert max(medias, key=medias.get) == "J" and medias["J"] == 18.4
    assert "18,4 turnos contra 20,0" in texto and "21,0" not in texto


def test_limites_que_o_cetico_cobrou(texto):
    for limite in ("quando embaralhamos as mensagens, a piora não ficou clara",
                   "exemplos que escolhemos", "já era uma peça trocada",
                   "decidiu seguir mesmo assim, como exceção", "O que C sabe não é firme",
                   "A acertou por cautela", "um diário do que já aconteceu"):
        assert limite in texto, limite


def test_numeros_da_segunda_descoberta():
    troca = gerar.resumo("etapa3_troca_passo2")
    assert troca["provas_com_a_azul_certa"] == 3
    assert not any(c["sentiu_a_perda_na_vida_6"] for c in troca["copias"])
    ordens = gerar.resumo("etapa4_ordens_passo2")["resultado"]
    assert (ordens["ouviu"], ordens["de"], ordens["veredito"]) == (
        {"A": 4, "B": 1}, 6, "não ficou claro")


def test_numeros_da_terceira_descoberta():
    assert gerar.resumo("etapa4_sem_troca")["resultado"]["copias_que_comeram"] == 3
    comeram = {k[:2] for k, p in gerar.resumo("etapa4_ordens_passo2")["pedacos"].items()
               if k.endswith("-vida") and p["tentativas"]["azul"]["molhado"]["comeu"]}
    assert len(comeram) == 5
    sabiam = gerar.resumo("etapa4_sem_troca")["resultado"]["partes_que_sabiam"]
    assert sabiam == {"antes": 7, "fim": 6}


def test_nao_diz_o_que_nao_foi_mostrado(texto):
    for proibida in ("provamos", "ficou provado", "a ordem importa", "sobreviveu à troca"):
        assert proibida not in texto.lower()
    assert texto.count("uma pista, não uma prova") >= 3
    assert texto.count("<b>Não cumpriu</b>") == 2


def test_nao_busca_nada_na_internet(pagina):
    sem_dados = re.sub(r"base64,[A-Za-z0-9+/=]+", "", pagina)
    enderecos = set(re.findall(r"https?://[^\s'\")]+", sem_dados))
    assert enderecos <= {"http://www.w3.org/2000/svg"}
    assert not re.search(r"\b(fetch|XMLHttpRequest|WebSocket|sendBeacon)\b", sem_dados)
