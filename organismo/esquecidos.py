"""Mostra o que cada parte diz que nunca foi testado, ao lado do que o Teseu fez de verdade.

    python3 -m organismo.esquecidos etapa2_normal_e

O programa só ajuda a achar as frases. A conta é uma leitura da memória inteira, com a regra do
ROADMAP.md.
"""

import json
import re
import sys
from collections import Counter

from organismo.partes import ORDEM
from organismo.vidas import RESULTADOS

NUNCA = re.compile(r"[^.;\n]*?(?:n[ãa]o testad|nunca testad|sem teste|n[ãa]o observad|nunca foi|"
                   r"nunca comid|n[ãa]o foi (?:testad|medid)|nunca medid|nunca confirmad|"
                   r"n[ãa]o testei|experimentad|pendente|falta testar|sem dados|desconhecid)"
                   r"[^.;\n]*", re.IGNORECASE)


def frases(memoria: str) -> list[str]:
    return [f.strip() for f in NUNCA.findall(memoria)]


def o_que_fez(vidas: list[dict]) -> Counter:
    return Counter(t["acao"] + ((" no molhado" if t["chao_molhado"] else " no seco")
                                if t["acao"].startswith("comer_") else "")
                   for v in vidas for t in v["turnos"])


def main() -> None:
    for nome in sys.argv[1:]:
        vidas = json.loads((RESULTADOS / nome / "resumo.json").read_text())["vidas"]
        print(f"=== {nome}\nfez: {dict(o_que_fez(vidas))}")
        # Vida cortada pelo limite não guarda memória: vale a da última vida que acabou.
        ultima = max(v["vida"] for v in vidas if not v["cortada_pelo_limite"])
        print(f"memória do fim da vida {ultima}")
        for parte in ORDEM:
            fim = RESULTADOS / nome / "memorias" / f"depois_da_vida_{ultima}" / f"{parte}.md"
            for frase in frases(fim.read_text()):
                print(f"{parte}: {frase}")


if __name__ == "__main__":
    main()
