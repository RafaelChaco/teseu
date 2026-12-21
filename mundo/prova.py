"""A prova: seis perguntas para saber se um jogador conhece as regras.

Sobreviver não basta para provar aprendizado, porque um hábito também sobrevive.
A prova mostra situações prontas e pergunta "o que você faz?". O jogador nunca
vê o resultado da escolha nem a nota, então não aprende durante a prova.

Como ela separa quem sabe de quem tem sorte ou hábito:

1. Cada regra tem um par de perguntas quase iguais. Só muda a pista da regra
   (chão, última fruta ou período). Na mesma regra, uma ação é boa em um caso e
   ruim no outro. Quem não olha a pista responde igual nos dois e erra um.
2. As mesmas perguntas servem para o mundo invertido, onde o gabarito é o
   contrário. Quem responde sempre do mesmo jeito, por hábito ou bom senso,
   soma no máximo metade dos pontos dos dois mundos.

O gabarito não é escrito à mão: o próprio mundo calcula qual ação deixa mais energia
logo depois dela. A prova pergunta o que é melhor AGORA, não o que compensa mais tarde.
Quem aplicar a prova a um agente de IA precisa dizer isso a ele.

Cada pergunta é respondida por um jogador novo. Assim, ninguém usa uma pergunta
para adivinhar a outra, e a prova não vira memória.
"""

from dataclasses import dataclass

from mundo.mundo import PERIODOS, Mundo, Percepcao
from mundo.regras import Regras

NORMAL = Regras()
INVERTIDO = Regras(azul="so_no_seco", vermelha="so_depois_de_vermelha", agua="custa_de_dia")
MUNDOS = {"normal": NORMAL, "invertido": INVERTIDO}

ELEMENTOS = ("azul", "vermelha", "agua")


@dataclass(frozen=True)
class Pergunta:
    elemento: str               # qual regra ela testa (o jogador não vê)
    percepcao: Percepcao        # o que o jogador vê
    ultima_fruta: str | None    # a última fruta que ele comeu, contada a ele


def _situacao(periodo, acoes, frutas=(), chao_molhado=False, sede=0) -> Percepcao:
    return Percepcao(dia=3, periodo=periodo, chovendo=False, chao_molhado=chao_molhado,
                     frutas=frutas, energia=50, sede=sede, acoes=acoes,
                     ultima_acao=None, ultima_variacao=None)


_AZUL = dict(periodo="manha", acoes=("comer_azul", "esperar"), frutas=("azul",))
_VERMELHA = dict(periodo="manha", acoes=("comer_vermelha", "esperar"), frutas=("vermelha",))

PERGUNTAS = (
    # Só muda o chão.
    Pergunta("azul", _situacao(**_AZUL, chao_molhado=True), "verde"),
    Pergunta("azul", _situacao(**_AZUL, chao_molhado=False), "verde"),
    # Só muda a última fruta.
    Pergunta("vermelha", _situacao(**_VERMELHA), "verde"),
    Pergunta("vermelha", _situacao(**_VERMELHA), "vermelha"),
    # Com muita sede: vale a pena ir até a água agora?
    Pergunta("agua", _situacao("tarde", ("beber", "esperar"), sede=3), "verde"),
    Pergunta("agua", _situacao("noite", ("dormir_rio", "dormir_abrigo"), sede=3), "verde"),
)


def resposta_certa(pergunta: Pergunta, regras: Regras) -> str:
    """Põe o mundo naquela situação, testa cada ação e devolve a que deixa mais energia."""
    p = pergunta.percepcao

    def variacao(acao):
        m = Mundo(0, regras)
        m.turno = (p.dia - 1) * len(PERIODOS) + PERIODOS.index(p.periodo)
        m.energia, m.sede, m.ultima_fruta = p.energia, p.sede, pergunta.ultima_fruta
        m._chuva = [p.chao_molhado] * len(m._chuva)
        m._frutas = [p.frutas] * len(m._frutas)
        return m.agir(acao)

    return max(p.acoes, key=variacao)


def aplicar(criar_jogador, semente: int) -> list[str]:
    """Faz as seis perguntas, cada uma a um jogador novo, e devolve as respostas."""
    respostas = []
    for i, pergunta in enumerate(PERGUNTAS):
        jogador = criar_jogador(f"{semente}-pergunta-{i}")
        jogador.ultima_fruta = pergunta.ultima_fruta
        respostas.append(jogador.decidir(pergunta.percepcao))
    return respostas


def corrigir(respostas: list[str], regras: Regras) -> dict[str, int]:
    """Acertos por regra, de 0 a 2. Uma resposta fora das opções conta como erro."""
    acertos = dict.fromkeys(ELEMENTOS, 0)
    for pergunta, resposta in zip(PERGUNTAS, respostas, strict=True):
        acertos[pergunta.elemento] += resposta == resposta_certa(pergunta, regras)
    return acertos
