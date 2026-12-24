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
    """O que a página escreve por conta própria: o modelo, as legendas e o roteiro."""
    return " ".join("".join((SITE / nome).read_text(encoding="utf-8")
                            for nome in ("modelo.html", "historia.json", "roteiro.js")).split())


def gravadas(lado: dict) -> dict:
    """As respostas gravadas de uma vida, por turno e parte."""
    filtro = {k: v for k, v in lado.items() if k != "pasta"}
    return {(c["turno"], c["parte"]): c["saida"] for c in gerar.conversas(lado["pasta"])
            if c["fase"] == "vida" and all(c.get(k) == v for k, v in filtro.items())}


def pedacos(citacao: str) -> list[str]:
    return [p.strip() for p in citacao.split(gerar.CORTE) if p.strip()]


def test_index_esta_em_dia(pagina):
    assert pagina == gerar.montar(), "rode python3 site/gerar.py"


def test_falas_sao_as_gravadas(dados):
    for nome, lados in gerar.PARES.items():
        for lado, partida in zip(lados, dados[nome]["turnos"], strict=True):
            saidas = gravadas(lado)
            assert len(saidas) == 5 * len(partida)
            for i, turno in enumerate(partida):
                assert json.dumps(turno["fala"], ensure_ascii=False)[1:-1] in saidas[i, "acao"]


def test_falas_e_memorias_escolhidas_estao_nas_conversas(dados):
    """Confere sem usar as contas do gerador: cada pedaço tem que estar na resposta daquele turno."""
    vistas = 0
    for nome, lados in gerar.PARES.items():
        for i, lado in enumerate(lados):
            saidas = {k: " ".join(v.replace("\\n", " ").split()) for k, v in gravadas(lado).items()}
            for passo in dados[nome]["passos"]:
                escolha = passo["lados"][i]
                if escolha is None or passo["prova"]:
                    continue
                turno = passo["turno"] - 1
                if escolha["fala"]:
                    parte, fala = escolha["fala"]
                    assert all(p in saidas[turno, parte] for p in pedacos(fala)), fala
                    vistas += 1
                if escolha["memoria"]:
                    assert all(p in saidas[turno, "acao"] for p in pedacos(escolha["memoria"]))
                    vistas += 1
    assert vistas == 25


def test_fala_da_prova_e_a_gravada(dados):
    prova = dados["troca"]["passos"][-1]
    assert prova["prova"]
    for lado, escolha in zip(gerar.PROVAS, prova["lados"], strict=True):
        original = gerar.prova(lado)
        assert original["molhado"]["acao"] == "esperar"
        assert all(p in original["molhado"]["fala"] for p in pedacos(escolha["fala"][1]))


def test_memoria_vazia_so_quando_nao_fala_da_azul(dados):
    vazias = [(nome, p["turno"], i) for nome, h in dados.items() for p in h["passos"]
              for i, lado in enumerate(p["lados"]) if lado and lado["memoria"] == ""]
    assert vazias == [("troca", 1, 1)]
    assert dados["troca"]["turnos"][1][0]["trecho"] == ""


def test_recusou_as_sete(dados):
    molhadas = [t["acao"] for t in dados["aprende"]["turnos"][1] if t["molhado"] and "azul" in t["frutas"]]
    assert len(molhadas) == 7 and "comer_azul" not in molhadas


def test_as_duas_copias_comem_no_turno_16(dados):
    for partida in dados["esquece"]["turnos"]:
        t = partida[15]
        assert (t["acao"], t["molhado"], t["variacao"]) == ("comer_azul", True, -31)


def test_chuva_e_chao_batem_com_o_mundo(dados):
    from mundo.mundo import Mundo
    for nome, sementes in {"aprende": (3013, 3014), "troca": (3037, 3037),
                           "esquece": (3041, 3041)}.items():
        for semente, partida in zip(sementes, dados[nome]["turnos"], strict=True):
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
    original = "Azul em chão molhado NUNCA testada; Vermelha custa -31."
    assert gerar.confere("[…] NUNCA testada […]", original)
    for errada in ("[…] a azul é uma delícia […]", "NUNCA testada […]", "[…] NUNCA testada",
                   "[…] custa […] Azul em chão […]"):
        with pytest.raises(SystemExit):
            gerar.confere(errada, original)


def test_numeros_da_primeira_descoberta(texto):
    antes, depois = (sum(linha[i] for linha in gerar.cinco_teseus()) for i in (1, 2))
    assert (antes, depois) == (3, 11)
    assert "acertaram 11 de 15 provas sobre a azul. Antes de viver, tinham acertado 3" in texto


def test_ninguem_viveu_mais_que_o_habito(texto):
    medias = {nome: sum(v["turnos"] if isinstance(v["turnos"], int) else len(v["turnos"])
                        for v in gerar.resumo(pasta)["vidas"]) / 5
              for nome, pasta in gerar.CINCO.items()}
    assert max(medias, key=medias.get) == "J" and medias["J"] == 18.4   # o hábito fez 20,0
    assert "Nenhum dos cinco viveu mais, em média, que um hábito simples" in texto


def test_limites_que_o_cetico_cobrou(texto):
    for limite in ("Quando embaralhamos as mensagens, a piora não ficou clara",
                   "são exemplos que escolhemos, não uma média", "que já tinha sido trocada antes",
                   "foram por cautela, não por saber", "Um dos cinco piorou", "São só três cópias",
                   "Errar de novo não prova que ele esqueceu", "mais chances de errar",
                   "de 7 para 6 acertos em 12", "errou uma de três quando refizemos",
                   "5 de 12 provas",
                   "não quer dizer que trocar peças não atrapalha", "Com novas trocas, 5 de 6"):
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


def test_o_roteiro_acha_as_pecas_da_pagina():
    """Mudar o nome de um estilo em modelo.html não pode quebrar a animação."""
    modelo = (gerar.AQUI / "modelo.html").read_text(encoding="utf-8")
    roteiro = (gerar.AQUI / "roteiro.js").read_text(encoding="utf-8")
    for tipo, nome in re.findall(r'= \$\("([.#])([\w-]*\w)[" ]', roteiro):
        atributo = "class" if tipo == "." else "id"
        assert re.search(rf'{atributo}="([^"]* )?{nome}[ "]', modelo + roteiro), tipo + nome


def test_slides_de_resultado(pagina):
    slides = re.findall(r'<section class="saldo">.*?</section>', pagina, re.S)
    assert [re.findall(r'data-b="(.*?)"', s) for s in slides] == [["3/15", "11/15"], ["3/3"], ["3/3"]]
    for slide in slides:
        assert slide.count("Mas calma") == 1 and "<li" not in slide


def test_numeros_do_pop_up(texto):
    linhas = {p.parent.name: sum(1 for _ in open(p, encoding="utf-8"))
              for p in (gerar.RAIZ / "resultados").glob("etapa*/conversas.jsonl")}
    assert 12_800 < sum(linhas.values()) < 13_000 and "quase 13 mil consultas" in texto
    assert linhas["etapa4_ordens_passo2"] == 2480 and "usaram 2.480 consultas" in texto
    assert "Em uma ordem, as peças novas aprenderam só de ouvir em 4 de 6 provas. Na outra, em 1 de 6" in texto


def test_nao_diz_o_que_nao_foi_mostrado(texto):
    for proibida in ("provamos", "ficou provado", "a ordem importa", "sobreviveu à troca"):
        assert proibida not in texto.lower()
    assert "São pistas, não provas" in texto and texto.count("Mas calma") == 3
    assert "Duas das quatro etapas do experimento, a 2 e a 4, não cumpriram o critério" in texto
    assert "Caíram 2 de 4 medidas na primeira e 3 de 4 na segunda. Tínhamos exigido as 4" in texto


def test_nao_busca_nada_na_internet(pagina):
    sem_dados = re.sub(r"base64,[A-Za-z0-9+/=]+", "", pagina)
    # O link para o código só abre se a pessoa clicar: a página não busca nada dele.
    link = '<a class="codigo" href="https://github.com/RafaelChaco/teseu" '
    assert sem_dados.count(link) == 1
    enderecos = set(re.findall(r"https?://[^\s'\")]+", sem_dados.replace(link, "")))
    assert enderecos <= {"http://www.w3.org/2000/svg"}
    assert not re.search(r"\b(fetch|XMLHttpRequest|WebSocket|sendBeacon)\b", sem_dados)
