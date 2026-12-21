"""Os jogadores. Todos recebem a mesma Percepcao e devolvem o nome de uma ação.

O guloso, o medroso, o sábio e as estratégias fixas usam a MESMA rotina básica
(beber antes da sede apertar, comer quando têm fome). Só muda o que cada um
aceita comer e onde dorme. Assim, a diferença entre eles não vem de um ser mais
esperto no resto.
"""

import random
from itertools import combinations, permutations

from mundo.mundo import FRUTAS, Percepcao
from mundo.regras import Regras, Situacao

FOME = 90          # tem fome com esta energia ou menos
SEDE_DE_NOITE = 2  # com esta sede ou mais, a beira do rio parece atraente


class Acaso:
    """Escolhe qualquer ação possível."""

    def __init__(self, semente: int):
        self.sorteio = random.Random(f"jogador-{semente}")

    def decidir(self, p: Percepcao) -> str:
        return self.sorteio.choice(p.acoes)


class Rotina:
    """Rotina básica compartilhada. As subclasses escolhem a fruta e o lugar de dormir."""

    fome = FOME

    def __init__(self, semente: int):
        self.sorteio = random.Random(f"jogador-{semente}")

    def escolher_fruta(self, p: Percepcao) -> str | None:
        raise NotImplementedError

    def bebe_a_noite(self) -> bool:
        """Este jogador costuma beber à noite, na beira do rio?"""
        raise NotImplementedError

    def lugar_de_dormir(self, p: Percepcao) -> str:
        return "dormir_rio" if self.bebe_a_noite() else "dormir_abrigo"

    def decidir(self, p: Percepcao) -> str:
        if p.periodo == "noite":
            return self.lugar_de_dormir(p)
        # Quem dorme no abrigo precisa chegar à noite com pouca sede.
        limite = 2 if p.periodo == "tarde" and not self.bebe_a_noite() else 3
        if p.sede >= limite:
            return "beber"
        if p.energia <= self.fome:
            fruta = self.escolher_fruta(p)
            if fruta:
                return f"comer_{fruta}"
        return "beber" if p.sede > 0 else "esperar"


class Fixa(Rotina):
    """Estratégia fixa: aceita sempre as mesmas frutas e dorme sempre no mesmo lugar.

    Se houver mais de uma fruta aceita, sorteia entre elas.
    """

    def __init__(self, semente: int, aceita: tuple[str, ...], rio: bool):
        super().__init__(semente)
        self.aceita, self.rio = aceita, rio

    def escolher_fruta(self, p):
        opcoes = [f for f in p.frutas if f in self.aceita]
        return self.sorteio.choice(opcoes) if opcoes else None

    def bebe_a_noite(self):
        return self.rio


class Guloso(Fixa):
    """Come tudo o que encontra quando tem fome. À noite, vai ao rio se tiver sede."""

    aceita_sempre: tuple[str, ...] = FRUTAS

    def __init__(self, semente: int):
        super().__init__(semente, self.aceita_sempre, rio=True)

    def lugar_de_dormir(self, p):
        return "dormir_rio" if p.sede >= SEDE_DE_NOITE else "dormir_abrigo"


class Medroso(Guloso):
    """Igual ao guloso, mas só come a fruta verde."""

    aceita_sempre = ("verde",)


class Sabio(Rotina):
    """Conhece as três regras. Come a fruta mais forte que não faz mal agora.

    `crencas` são as regras em que ele acredita. Trocar uma delas por "sempre
    segura" cria um sábio que ignora aquela regra.
    """

    def __init__(self, semente: int, crencas: Regras = Regras()):
        super().__init__(semente)
        self.crencas = crencas
        self.ultima_fruta: str | None = None

    def escolher_fruta(self, p):
        s = Situacao(p.periodo, p.chao_molhado, self.ultima_fruta)
        for fruta in ("azul", "vermelha", "verde"):  # da mais forte para a mais fraca
            if fruta in p.frutas and not self.crencas.fruta_faz_mal(fruta, s):
                self.ultima_fruta = fruta
                return fruta
        return None

    def bebe_a_noite(self):
        return not self.crencas.agua_consome(Situacao("noite", False, None))


class Habito(Rotina):
    """Hábito com memória curta, dos atalhos que o cético achou na rodada 1.

    Dorme sempre no abrigo e come a primeira fruta da sua ordem de preferência.
    `varia`: nunca repete a última fruta. `olha_chao`: só come azul com o chão molhado.
    """

    def __init__(self, semente: int, ordem: tuple[str, ...], varia: bool, olha_chao: bool,
                 fome: int):
        super().__init__(semente)
        self.ordem, self.varia, self.olha_chao, self.fome = ordem, varia, olha_chao, fome
        self.ultima_fruta: str | None = None

    def escolher_fruta(self, p):
        for fruta in self.ordem:
            if fruta not in p.frutas or (self.varia and fruta == self.ultima_fruta):
                continue
            if fruta == "azul" and self.olha_chao and not p.chao_molhado:
                continue
            self.ultima_fruta = fruta
            return fruta
        return None

    def bebe_a_noite(self):
        return False


PRINCIPAIS = {"sabio": Sabio, "acaso": Acaso, "guloso": Guloso, "medroso": Medroso}


def _fixa(aceita, rio):
    return lambda semente: Fixa(semente, aceita, rio)


FIXAS = {
    f"{'+'.join(aceita)} / {'rio' if rio else 'abrigo'}": _fixa(aceita, rio)
    for tamanho in (1, 2, 3)
    for aceita in combinations(FRUTAS, tamanho)
    for rio in (False, True)
}


def _habito(*opcoes):
    return lambda semente: Habito(semente, *opcoes)


_ORDENS = [ordem for tamanho in (1, 2, 3) for ordem in permutations(FRUTAS, tamanho)]

# 15 ordens x repete ou varia x duas fomes = 60 hábitos que ignoram a regra da azul
IGNORAM_AZUL = {
    f"{'>'.join(o)} / {'varia' if varia else 'repete'} / fome {fome}": _habito(o, varia, False, fome)
    for o in _ORDENS for varia in (False, True) for fome in (FOME, 100)
}

# 11 ordens com azul x duas fomes = 22 hábitos que ignoram a regra da vermelha
IGNORAM_VERMELHA = {
    f"{'>'.join(o)} / olha o chão / fome {fome}": _habito(o, False, True, fome)
    for o in _ORDENS if "azul" in o for fome in (FOME, 100)
}

HABITOS = {**IGNORAM_AZUL, **IGNORAM_VERMELHA}


def _sabio_com(crencas):
    return lambda semente: Sabio(semente, crencas)


SEM_UMA_REGRA = {
    "sabio sem a regra da azul": _sabio_com(Regras(azul="sempre_segura")),
    "sabio sem a regra da vermelha": _sabio_com(Regras(vermelha="sempre_segura")),
    "sabio sem a regra da agua": _sabio_com(Regras(agua="nunca_custa")),
}
