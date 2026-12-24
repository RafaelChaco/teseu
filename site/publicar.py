"""Prepara o que vai para a internet: python3 site/publicar.py

O Vercel roda isto sozinho a cada mudança na main. Só dois arquivos vão para a pasta `publico/`: a
página e a imagem de capa. A página ganha as linhas que o LinkedIn lê para mostrar o link.
"""

import os
import shutil
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TITULO = "O Cérebro de Teseu"
FRASE = "Cinco agentes de IA formam um só organismo. O que fica do que ele aprendeu quando trocamos as peças?"


def com_capa(html: str, endereco: str) -> str:
    """A imagem precisa do endereço completo, que só existe depois que o site tem um nome."""
    linhas = [("og:type", "website"), ("og:title", TITULO), ("og:description", FRASE)]
    if endereco:
        linhas += [("og:url", f"https://{endereco}/"), ("og:image", f"https://{endereco}/capa.png"),
                   ("og:image:width", "2400"), ("og:image:height", "1260"),
                   ("og:image:alt", "O navio de Teseu no mar")]
    marcas = "".join(f'<meta property="{nome}" content="{valor}">\n' for nome, valor in linhas)
    if html.count("<style>") != 1:
        raise SystemExit("a página mudou: não sei onde pôr as linhas da capa")
    return html.replace("<style>", marcas + "<style>")


def publicar(destino: Path, endereco: str) -> None:
    destino.mkdir(exist_ok=True)
    html = (AQUI / "index.html").read_text(encoding="utf-8")
    (destino / "index.html").write_text(com_capa(html, endereco), encoding="utf-8")
    shutil.copy(AQUI / "capa.png", destino / "capa.png")


if __name__ == "__main__":
    nome = os.environ.get("VERCEL_PROJECT_PRODUCTION_URL", "")
    publicar(AQUI.parent / "publico", nome)
    print(f"publico/ pronta para https://{nome}" if nome else "publico/ pronta, sem endereço: o link sai sem a imagem")
