"""Como falar com uma parte: cada consulta é uma chamada nova ao Claude Code.

A parte roda sem ferramentas, em uma pasta vazia, e sem ler as configurações do
projeto. Assim, ela não tem como ver os arquivos nem as regras.
"""

import json
import os
import subprocess
import tempfile
import threading
import time

MODELO = "haiku"  # o menor modelo: gasta menos do limite do plano
ESPERA_MAXIMA = 90  # segundos

# Variáveis que poderiam levar informação do projeto ou da conta para a parte.
ESCONDER = ("CLAUDE_ADDITIONAL_DIRECTORIES", "CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD",
            "CLAUDE_CODE_USER_EMAIL")


class LimiteAtingido(Exception):
    """O piloto não pode fazer mais consultas."""


class Contador:
    """Conta as consultas e impede passar do limite aprovado. Tentativa com erro também conta."""

    def __init__(self, limite: int):
        self.limite, self.usadas, self._trava = limite, 0, threading.Lock()
        self._motivo: Exception | None = None

    @property
    def restantes(self) -> int:
        return self.limite - self.usadas

    def fechar(self, motivo: Exception) -> None:
        """Depois disto, nenhuma consulta nova começa, nem as que rodam em paralelo."""
        with self._trava:
            self._motivo = self._motivo or motivo

    def gastar(self) -> int:
        with self._trava:
            if self._motivo:
                raise self._motivo
            if self.usadas >= self.limite:
                raise LimiteAtingido(f"limite de {self.limite} consultas")
            self.usadas += 1
            return self.usadas


class CerebroClaude:
    """Consulta de verdade. Devolve o texto e as medidas de gasto."""

    def __init__(self, modelo: str = MODELO):
        self.modelo = modelo

    def __call__(self, instrucoes: str, entrada: str) -> tuple[str, dict]:
        comando = ["claude", "-p", "--model", self.modelo, "--tools", "",
                   "--setting-sources", "", "--strict-mcp-config", "--disable-slash-commands",
                   "--no-session-persistence", "--system-prompt", instrucoes,
                   "--output-format", "stream-json", "--verbose"]
        ambiente = {k: v for k, v in os.environ.items() if k not in ESCONDER}
        inicio = time.monotonic()
        with tempfile.TemporaryDirectory() as pasta_vazia:
            r = subprocess.run(comando, input=entrada, capture_output=True, text=True,
                               cwd=pasta_vazia, env=ambiente, timeout=ESPERA_MAXIMA)
        return ler_saida(r.stdout, time.monotonic() - inicio)


def ler_saida(texto: str, segundos: float) -> tuple[str, dict]:
    """Separa a resposta final e o aviso de limite do plano, se ele vier."""
    final, limite = None, None
    for linha in texto.splitlines():
        try:
            evento = json.loads(linha)
        except ValueError:
            continue
        if evento.get("type") == "result":
            final = evento
        elif evento.get("type") == "rate_limit_event":
            limite = evento.get("rate_limit_info")
    if final is None or final.get("is_error"):
        raise RuntimeError(f"consulta falhou: {(final or {}).get('result', 'sem resposta')}")
    uso = final.get("usage", {})
    return final["result"], {
        "segundos": round(segundos, 1),
        "tokens_entrada": sum(uso.get(k, 0) for k in (
            "input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")),
        "tokens_saida": uso.get("output_tokens", 0),
        "custo_equivalente_usd": final.get("total_cost_usd", 0),
        "modelo": list(final.get("modelUsage", {})),
        "limite_do_plano": limite}
