"""O que vai para a internet: só a página e a capa."""

import importlib.util
import struct
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
_ficha = importlib.util.spec_from_file_location("publicar_site", SITE / "publicar.py")
publicar = importlib.util.module_from_spec(_ficha)
_ficha.loader.exec_module(publicar)


def test_so_a_pagina_e_a_capa_vao_ao_ar(tmp_path):
    publicar.publicar(tmp_path / "p", "teseu.exemplo")
    assert {f.name for f in (tmp_path / "p").iterdir()} == {"index.html", "capa.png"}
    html = (tmp_path / "p" / "index.html").read_text(encoding="utf-8")
    assert '<meta property="og:image" content="https://teseu.exemplo/capa.png">' in html
    # Tirando as linhas da capa, a página é a mesma.
    limpa = "".join(x for x in html.splitlines(True) if not x.startswith('<meta property="og:'))
    assert limpa == (SITE / "index.html").read_text(encoding="utf-8")


def test_sem_endereco_nao_inventa_a_imagem(tmp_path):
    publicar.publicar(tmp_path / "p", "")
    assert "og:image" not in (tmp_path / "p" / "index.html").read_text(encoding="utf-8")


def test_a_capa_tem_o_tamanho_que_a_pagina_diz():
    largura, altura = struct.unpack(">II", (SITE / "capa.png").read_bytes()[16:24])
    assert (largura, altura) == (2400, 1260)
    assert publicar.FRASE in (SITE / "modelo.html").read_text(encoding="utf-8")
