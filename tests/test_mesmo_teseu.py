"""O Teseu continua o mesmo? Refaz o teste do Teseu C com as respostas gravadas dele.

Cada entrada precisa ser igual à gravada, letra por letra. Se uma mudança no código alterar o que
uma parte recebe, este teste falha. Nenhuma IA é consultada.
"""

import json

from organismo.partes import ORDEM, instrucoes
from organismo.teseu import Teseu
from organismo.vidas import RESULTADOS, rodar

ORIGINAL = RESULTADOS / "etapa2_repeticao_c"


def chave(parte, onde):
    return parte, *(onde.get(k) for k in ("fase", "vez", "vida", "turno", "pergunta"))


def test_refazer_o_teseu_c_da_o_mesmo_resultado(tmp_path, monkeypatch):
    linhas = (ORIGINAL / "conversas.jsonl").read_text().splitlines()
    gravadas = {chave(c["parte"], c): c for c in map(json.loads, linhas)}
    assert len(gravadas) == 555
    diferentes = []

    class Refeito(Teseu):
        def _consultar(self, parte, situacao, memorias, onde):
            c = gravadas.pop(chave(parte, onde))

            def responder(texto_fixo, entrada):
                if (texto_fixo, entrada) != (instrucoes(parte, True), c["entrada"]):
                    diferentes.append(c["consulta"])
                return c["saida"], {}

            unico = Teseu(responder, self.contador, self.semente, com_diario=True)
            unico.diarios = self.diarios
            return Teseu._consultar(unico, parte, situacao, memorias, onde)

    monkeypatch.setattr("organismo.vidas.Teseu", Refeito)
    r = rodar(None, tmp_path / "c", dict.fromkeys(ORDEM, ""), range(3012, 3017),
              com_diario=True, provas_antes=3, primeira_vida=1)
    antigo = json.loads((ORIGINAL / "resumo.json").read_text())
    assert r["interrompido"] is None and not gravadas and not diferentes
    assert json.loads(json.dumps(r["vidas"])) == antigo["vidas"]
    assert r["provas_depois"] == antigo["provas_depois"]
