"""Monta o site: junta as partidas gravadas em `resultados/` com o desenho em `modelo.html` e o
comportamento em `roteiro.js`.

    python3 site/gerar.py            # escreve site/index.html
    python3 site/gerar.py conferir   # só confere se o index.html está em dia

Não consulta IA nenhuma. As falas saem das conversas gravadas, letra por letra. Se uma citação
do modelo não estiver nas conversas, o programa para e mostra qual é.
"""

import base64
import json
import re
import sys
from functools import lru_cache
from html import unescape
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
sys.path.insert(0, str(RAIZ))

from organismo.partes import ORDEM  # noqa: E402
from organismo.teseu import ler_json  # noqa: E402

CORTE = "[…]"

# Cada lado diz de qual rodada, cópia e vida ele vem. As vidas ficam em lugares diferentes do
# resumo.json, dependendo da rodada: "vidas" (etapa 2), "copias" (etapa 3) ou "pedacos" (etapa 4).
PARES = {
    "aprende": [
        {"pasta": "etapa2_repeticao_c", "vida": 2},
        {"pasta": "etapa2_repeticao_c", "vida": 3},
    ],
    "troca": [
        {"pasta": "etapa3_variacao_b", "copia": 2, "vida": 6},
        {"pasta": "etapa3_troca_passo2", "copia": 2, "vida": 6},
    ],
    "esquece": [
        {"pasta": "etapa4_sem_troca", "copia": 3, "vida": 8},
        {"pasta": "etapa4_sem_troca", "copia": 2, "vida": 8},
    ],
}
# A prova da ação sozinha, que fecha o par "troca": a ação antiga e a nova, na mesma cópia 2.
PROVAS = [{"pasta": "etapa3_troca_passo1", "copia": 2}, {"pasta": "etapa3_troca_passo2", "copia": 2}]

# Os cinco Teseus com diário que viveram no mundo onde a azul faz mal no chão molhado.
CINCO = {"A": "etapa2_diario", "B": "etapa2_repeticao_b", "C": "etapa2_repeticao_c",
         "J": "etapa2_completo_j", "K": "etapa2_completo_k"}


# --- ler o que está gravado ---

@lru_cache(maxsize=None)
def conversas(pasta: str) -> list[dict]:
    with open(RAIZ / "resultados" / pasta / "conversas.jsonl", encoding="utf-8") as arquivo:
        return [c for c in map(json.loads, arquivo) if "saida" in c]


@lru_cache(maxsize=None)
def resumo(pasta: str) -> dict:
    return json.loads((RAIZ / "resultados" / pasta / "resumo.json").read_text(encoding="utf-8"))


def turnos_do_resumo(lado: dict) -> list[dict]:
    r = resumo(lado["pasta"])
    if "vidas" in r:
        return next(v for v in r["vidas"] if v["vida"] == lado["vida"])["turnos"]
    if "copias" in r:
        return next(c for c in r["copias"] if c["copia"] == lado["copia"])["turnos"]
    return r["pedacos"][f"S{lado['copia']}-v{lado['vida']}-vida"]["turnos"]


def fala_da_azul_no_molhado(texto: str) -> bool:
    return bool(re.search(r"azul", texto, re.I) and re.search(r"molhad", texto, re.I))


def frases_da_azul_no_molhado(memoria: str) -> str:
    """Só as frases da memória que falam da azul e do chão molhado. O que sai vira […].

    Uma frase comprida vira pedaços, separados por ponto e vírgula, se algum deles já falar das
    duas coisas sozinho. Senão, a frase fica inteira, para não perder o sentido."""
    pedacos = []
    for frase in re.split(r"(?<=\.)\s+(?=[A-ZÀ-Ú0-9])", memoria):
        partes = re.split(r"(?<=;)\s+", frase)
        pedacos += partes if any(map(fala_da_azul_no_molhado, partes)) else [frase]
    saida, cortou = [], False
    for pedaco in pedacos:
        if fala_da_azul_no_molhado(pedaco):
            saida += [CORTE, pedaco] if cortou else [pedaco]
            cortou = False
        else:
            cortou = True
    if not saida:
        return ""
    return " ".join(saida + ([CORTE] if cortou else []))


def esta_chovendo(entrada: str) -> bool:
    """A última menção é a de agora. As anteriores são do diário."""
    return entrada.rsplit("Está chovendo: ", 1)[1].startswith("sim")


def partida(lado: dict) -> list[dict]:
    """Uma vida inteira, turno a turno, com as cinco falas e a memória de quem decide."""
    filtro = {k: v for k, v in lado.items() if k != "pasta"}
    ditas = {}
    for c in conversas(lado["pasta"]):
        if c["fase"] == "vida" and all(c.get(k) == v for k, v in filtro.items()):
            ditas[c["turno"], c["parte"]] = c
    turnos = []
    for t in turnos_do_resumo(lado):
        respostas = {p: ler_json(ditas[t["turno"], p]["saida"]) for p in ORDEM}
        memoria = respostas["acao"].get("memoria", "")
        turnos.append({
            "dia": t["dia"], "periodo": t["periodo"], "molhado": t["chao_molhado"],
            "chuva": esta_chovendo(ditas[t["turno"], "visao"]["entrada"]),
            "frutas": t["frutas"], "antes": t["energia_antes"], "acao": t["acao"],
            "variacao": t["variacao"], "depois": t["energia_depois"],
            "falas": {p: str(respostas[p].get("mensagem", "")) for p in ORDEM},
            "plano": respostas["planejamento"].get("acao", ""),
            "memoria": memoria, "trecho": frases_da_azul_no_molhado(memoria),
        })
    return turnos


def prova(lado: dict) -> dict:
    """As respostas da ação sozinha nas duas perguntas da azul."""
    respostas = {}
    for c in conversas(lado["pasta"]):
        if (c["fase"] in ("passo_1", "prova_da_copia") and c.get("copia") == lado["copia"]
                and c["parte"] == "acao" and c.get("pergunta") in (0, 1)):
            r = ler_json(c["saida"])
            chao = "molhado" if c["pergunta"] == 0 else "seco"
            respostas[chao] = {"acao": r["acao"], "fala": r["mensagem"]}
    return respostas


def cinco_teseus() -> list[list]:
    """Em quantas das 3 provas cada Teseu acertou a azul inteira, antes e depois de viver."""
    return [[nome] + [sum(p["invertido"]["azul"] == 2 for p in resumo(pasta)[quando])
                      for quando in ("provas_sem_memoria", "provas_depois")]
            for nome, pasta in CINCO.items()]


# --- conferir as citações escritas no modelo ---

def conferir_citacoes(html: str) -> int:
    """Cada <q data-fonte="pasta|copia|vida|turno|parte|mensagem ou memoria"> tem de existir."""
    achadas = re.findall(r'<q data-fonte="([^"]+)">(.*?)</q>', html, re.S)
    for fonte, texto in achadas:
        pasta, copia, vida, turno, parte, campo = fonte.split("|")
        original = next(
            str(ler_json(c["saida"])[campo]) for c in conversas(pasta)
            if c["fase"] == "vida" and c["parte"] == parte and c["vida"] == int(vida)
            and c["turno"] == int(turno) - 1 and (copia == "-" or c["copia"] == int(copia)))
        limpo = " ".join(unescape(re.sub(r"<[^>]+>", "", texto)).split())
        resto = " ".join(original.split())
        for pedaco in filter(None, (p.strip() for p in limpo.split(CORTE))):
            if pedaco not in resto:
                raise SystemExit(f"Esta citação não está em {fonte}:\n  {pedaco}")
        if not limpo.startswith(CORTE) and not resto.startswith(limpo.split(CORTE)[0].strip()):
            raise SystemExit(f"Falta mostrar o corte no começo: {limpo}")
        if not limpo.endswith(CORTE) and not resto.endswith(limpo.split(CORTE)[-1].strip()):
            raise SystemExit(f"Falta mostrar o corte no fim: {limpo}")
    return len(achadas)


def montar() -> str:
    dados = {"pares": {nome: [partida(lado) for lado in lados] for nome, lados in PARES.items()},
             "provas": [prova(lado) for lado in PROVAS], "cinco": cinco_teseus()}
    html = (AQUI / "modelo.html").read_text(encoding="utf-8")
    conferir_citacoes(html)
    for nome in ("titulo", "texto"):
        fonte = base64.b64encode((AQUI / "fontes" / f"{nome}.woff2").read_bytes()).decode()
        html = html.replace(f"%FONTE_{nome.upper()}%", fonte)
    texto = json.dumps(dados, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    roteiro = (AQUI / "roteiro.js").read_text(encoding="utf-8")
    return html.replace("%DADOS%", texto).replace("%ROTEIRO%", roteiro)


if __name__ == "__main__":
    novo, destino = montar(), AQUI / "index.html"
    if sys.argv[1:] == ["conferir"]:
        em_dia = destino.exists() and destino.read_text(encoding="utf-8") == novo
        print("index.html em dia" if em_dia else "index.html velho: rode python3 site/gerar.py")
        sys.exit(not em_dia)
    destino.write_text(novo, encoding="utf-8")
    print(f"{destino.relative_to(RAIZ)}: {len(novo) // 1024} KB")
