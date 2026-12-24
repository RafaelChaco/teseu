"""O Plank sem o Teseu: só a pasta plank/, em uma pasta limpa, seguindo o README."""

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from plank import carregar, comparar, ler, salvar, trocar
from plank.exemplo import Robo

RAIZ = Path(__file__).parent.parent
README = (RAIZ / "plank" / "README.md").read_text(encoding="utf-8")
BLOCOS = re.findall(r"```(\w+)\n(.*?)```", README, re.DOTALL)


@pytest.fixture
def limpa(tmp_path):
    shutil.copytree(RAIZ / "plank", tmp_path / "plank",
                    ignore=shutil.ignore_patterns("__pycache__"))
    return tmp_path


def rodar(pasta, comando):
    ambiente = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
    ambiente["PYTHONUTF8"] = "1"
    r = subprocess.run([sys.executable, *comando.split()[1:]], cwd=pasta, env=ambiente,
                       capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stderr
    return r.stdout


def test_o_readme_funciona_do_zero(limpa):
    """Segue o README na ordem: cria cada arquivo, roda cada comando e confere cada resultado."""
    rodados = []
    for i, (tipo, texto) in enumerate(BLOCOS):
        if tipo == "python":
            comando = BLOCOS[i + 1][1]
            (limpa / comando.split()[1]).write_text(texto, encoding="utf-8")
        elif tipo == "bash":
            assert BLOCOS[i + 1] == ("text", rodar(limpa, texto))
            rodados.append(texto.strip())
    assert rodados == ["python3 -m plank.exemplo", "python3 passos.py", "python3 meu_agente.py"]


def test_plank_nao_depende_do_projeto(limpa):
    codigo = "import plank.exemplo, sys; print(any(m.split('.')[0] in ('organismo', 'mundo') " \
             "for m in sys.modules))"
    (limpa / "ver.py").write_text(codigo)
    assert rodar(limpa, "python3 ver.py") == "False\n"


def test_carregar_nao_mistura_e_salvar_nao_apaga(tmp_path):
    robo = Robo()
    robo.viver(["vermelha"])
    estado = salvar(robo, tmp_path / "r.json", 1, extras={"modelo": "x"})
    assert estado == ler(tmp_path / "r.json") and estado["modelo"] == "x"
    a, b = carregar(estado, Robo()), carregar(estado, Robo())
    a.viver(["azul"])
    assert b.diarios == estado["diarios"] == robo.diarios != a.diarios
    with pytest.raises(FileExistsError):
        salvar(robo, tmp_path / "r.json", 1)


def quebrado(**mudancas):
    robo = Robo()
    for nome, valor in mudancas.items():
        setattr(robo, nome, valor)
    return robo


@pytest.mark.parametrize("agente, aviso", [
    (object(), "precisa ter `instrucoes`"),
    (quebrado(memorias={"olhos": ""}), "mesmas partes"),
    (quebrado(memorias={"olhos": "", "decisao": None}), "precisa ser str"),
    (quebrado(diarios={"olhos": [], "decisao": ""}), "precisa ser list"),
])
def test_agente_que_nao_serve_da_um_aviso_claro(agente, aviso, tmp_path):
    with pytest.raises(ValueError, match=aviso):
        salvar(agente, tmp_path / "r.json", 1)
    assert not (tmp_path / "r.json").exists()


def test_os_outros_avisos(tmp_path):
    with pytest.raises(TypeError):  # não vira JSON: nenhum arquivo pela metade
        salvar(quebrado(diarios={"olhos": [object()], "decisao": []}), tmp_path / "r.json", 1)
    assert not (tmp_path / "r.json").exists()
    with pytest.raises(ValueError, match="já são do Plank"):
        salvar(Robo(), tmp_path / "r.json", 1, extras={"trocas": 3})
    estado = salvar(Robo(), tmp_path / "r.json", 1)
    with pytest.raises(ValueError, match="parte desconhecida"):
        trocar(estado, "cauda")
    with pytest.raises(ValueError, match="instruções mudaram"):
        carregar(estado, quebrado(instrucoes={"olhos": "outro", "decisao": "outro"}))
    with pytest.raises(ValueError, match="situações diferentes"):
        comparar(Robo().viver(["azul"]), Robo().viver(["vermelha"]), ["porta"])
    vida = Robo().viver(["azul", "azul"])
    assert comparar(vida, vida, ["porta"]) == {"iguais_ate_ali": 2, "turno": None}
