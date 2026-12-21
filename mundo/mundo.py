"""O mundo: dias, noites, chuva, frutas, água, abrigo, sede e energia.

O clima e as frutas da vida inteira são sorteados no começo, só a partir da
semente. Por isso dois jogadores com a mesma semente enfrentam o mesmo mundo,
não importa o que cada um faça.
"""

import random
from dataclasses import dataclass

from mundo.regras import Regras, Situacao

PERIODOS = ("manha", "tarde", "noite")
FRUTAS = ("verde", "vermelha", "azul")
MEMORIA_DO_CHAO = 3  # por quantos turnos o chão fica molhado depois da chuva


@dataclass(frozen=True)
class Config:
    """Todos os números do mundo ficam aqui, para serem fáceis de ajustar."""

    dias: int = 12
    energia_maxima: int = 100        # também é a energia inicial
    custo_do_turno: int = 14         # viver custa isto em todo turno
    ganho_verde: int = 15
    ganho_vermelha: int = 50
    ganho_azul: int = 50
    perda_fruta_ruim: int = 60       # no lugar do ganho, quando a fruta faz mal
    perda_agua: int = 50             # quando a água consome energia
    sede_maxima: int = 3             # turnos sem beber que não custam nada
    perda_sede: int = 20             # por turno acima da sede máxima
    chance_chuva: float = 0.23       # por turno
    chance_verde: float = 0.9        # de haver a fruta em cada turno de dia
    chance_vermelha: float = 0.8
    chance_azul: float = 0.8

    @property
    def turnos(self) -> int:
        return self.dias * len(PERIODOS)


@dataclass(frozen=True)
class Percepcao:
    """Tudo o que um jogador recebe. É igual para todos e não explica as regras."""

    dia: int
    periodo: str
    chovendo: bool
    chao_molhado: bool
    frutas: tuple[str, ...]
    energia: int
    sede: int                        # turnos desde a última vez que bebeu
    acoes: tuple[str, ...]           # o que dá para fazer agora
    ultima_acao: str | None
    ultima_variacao: int | None      # energia ganha ou perdida com a última ação;
                                     # se a ação matou, mostra a perda inteira


class Mundo:
    def __init__(self, semente: int, regras: Regras = Regras(), config: Config = Config()):
        self.semente, self.regras, self.config = semente, regras, config
        sorteio = random.Random(f"mundo-{semente}")

        # A chuva inclui 3 turnos antes do começo: a vida já pode iniciar com o chão molhado.
        self._chuva = [sorteio.random() < config.chance_chuva
                       for _ in range(MEMORIA_DO_CHAO + config.turnos)]
        chances = {"verde": config.chance_verde, "vermelha": config.chance_vermelha,
                   "azul": config.chance_azul}
        self._frutas = [tuple(f for f in FRUTAS if sorteio.random() < chances[f])
                        for _ in range(config.turnos)]

        self.turno = 0
        self.energia = config.energia_maxima
        self.sede = 0
        self.ultima_fruta: str | None = None
        self.ultima_acao: str | None = None
        self.ultima_variacao: int | None = None

    # --- o que está acontecendo agora ---

    @property
    def vivo(self) -> bool:
        return self.energia > 0

    @property
    def acabou(self) -> bool:
        return not self.vivo or self.turno >= self.config.turnos

    @property
    def chegou_ao_fim(self) -> bool:
        return self.vivo and self.turno >= self.config.turnos

    @property
    def _agora(self) -> int:
        # Depois do fim, o "agora" continua sendo o turno da última ação.
        return self.turno - 1 if self.acabou else self.turno

    def _periodo(self) -> str:
        return PERIODOS[self._agora % len(PERIODOS)]

    def _chao_molhado(self) -> bool:
        # Os 3 turnos anteriores; a chuva deste turno ainda não conta.
        return any(self._chuva[self._agora:self._agora + MEMORIA_DO_CHAO])

    def perceber(self) -> Percepcao:
        """O que o jogador vê agora. Depois do fim, não há mais ações, mas ele
        ainda vê o resultado da última. Assim, a perda que mata também aparece."""
        periodo = self._periodo()
        if self.acabou:
            frutas, acoes = (), ()
        elif periodo == "noite":
            frutas, acoes = (), ("dormir_abrigo", "dormir_rio")
        else:
            frutas = self._frutas[self.turno]
            acoes = tuple(f"comer_{f}" for f in frutas) + ("beber", "esperar")
        return Percepcao(
            dia=self._agora // len(PERIODOS) + 1, periodo=periodo,
            chovendo=self._chuva[self._agora + MEMORIA_DO_CHAO],
            chao_molhado=self._chao_molhado(), frutas=frutas,
            energia=self.energia, sede=self.sede, acoes=acoes,
            ultima_acao=self.ultima_acao, ultima_variacao=self.ultima_variacao)

    # --- o que o jogador faz ---

    def agir(self, acao: str) -> int:
        """Executa uma ação, avança um turno e devolve a variação de energia."""
        if acao not in self.perceber().acoes:
            raise ValueError(f"ação impossível agora: {acao}")
        c = self.config
        situacao = Situacao(self._periodo(), self._chao_molhado(), self.ultima_fruta)
        variacao = -c.custo_do_turno

        if acao.startswith("comer_"):
            fruta = acao.removeprefix("comer_")
            if self.regras.fruta_faz_mal(fruta, situacao):
                variacao -= c.perda_fruta_ruim
            else:
                variacao += getattr(c, f"ganho_{fruta}")
            self.ultima_fruta = fruta

        if acao in ("beber", "dormir_rio"):
            self.sede = 0
            if self.regras.agua_consome(situacao):
                variacao -= c.perda_agua
        else:
            self.sede += 1
            if self.sede > c.sede_maxima:
                variacao -= c.perda_sede

        antes = self.energia
        self.energia = max(0, min(c.energia_maxima, antes + variacao))
        # A energia para em 0 e em 100. Se a ação matou, mostramos a perda inteira.
        self.ultima_variacao = self.energia - antes if self.vivo else variacao
        self.ultima_acao = acao
        self.turno += 1
        return self.ultima_variacao
