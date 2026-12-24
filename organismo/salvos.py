"""O Plank ligado ao Teseu: o que só o Teseu tem e o Plank não precisa saber.

O Plank guarda qualquer agente feito de partes. Aqui ficam a semente, os tipos de diário e o que o
Teseu percebe em cada turno.
"""

import plank
from organismo.teseu import Teseu

O_QUE_ELE_VIU = ("periodo", "chao_molhado", "frutas", "ultima_fruta", "sede", "energia_antes")


def salvar(teseu: Teseu, arquivo, vida: int, trocas=()) -> dict:
    return plank.salvar(teseu, arquivo, vida, trocas,
                        extras={"semente": teseu.semente, "com_diario": teseu.com_diario,
                                "diario_completo": teseu.diario_completo})


def carregar(estado: dict, cerebro, contador, anotar=lambda registro: None) -> Teseu:
    """Um Teseu novo, igual ao salvo."""
    return plank.carregar(estado, Teseu(cerebro, contador, estado["semente"], anotar,
                                        estado["com_diario"], estado["diario_completo"]))


def comparar(uma: list[dict], outra: list[dict]) -> dict:
    """A primeira decisão diferente entre duas vidas no mesmo clima, com o dia em que foi."""
    r = plank.comparar(uma, outra, O_QUE_ELE_VIU)
    return r if r["turno"] is None else {**r, "dia": uma[r["turno"]]["dia"]}
