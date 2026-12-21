"""As três regras secretas.

Cada regra é uma função pequena que responde a uma pergunta: "isto faz mal agora?".
Ela recebe a Situacao, que só tem coisas que o jogador também pode perceber ou
lembrar. É isso que torna a regra descobrível.

Para trocar uma regra, escolha outro nome nas tabelas AZUL, VERMELHA e AGUA:

    Regras()                          # as três regras do ROADMAP
    Regras(azul="sempre_segura")      # desliga a regra da azul (teste da superstição)
    Regras(azul="so_no_seco")         # troca a regra pela versão invertida

As versões invertidas são "so_no_seco", "so_depois_de_vermelha" e "custa_de_dia".
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Situacao:
    periodo: str              # "manha", "tarde" ou "noite"
    chao_molhado: bool        # choveu em algum dos 3 turnos anteriores
    ultima_fruta: str | None  # última fruta comida, mesmo que há vários turnos


AZUL = {
    "depois_da_chuva": lambda s: not s.chao_molhado,
    "sempre_segura": lambda s: False,
    "so_no_seco": lambda s: s.chao_molhado,
}

VERMELHA = {
    "duas_seguidas": lambda s: s.ultima_fruta == "vermelha",
    "sempre_segura": lambda s: False,
    "so_depois_de_vermelha": lambda s: s.ultima_fruta != "vermelha",
    "so_de_manha": lambda s: s.periodo != "manha",
}

AGUA = {
    "custa_a_noite": lambda s: s.periodo == "noite",
    "nunca_custa": lambda s: False,
    "custa_de_dia": lambda s: s.periodo != "noite",
}


@dataclass(frozen=True)
class Regras:
    azul: str = "depois_da_chuva"
    vermelha: str = "duas_seguidas"
    agua: str = "custa_a_noite"

    def __post_init__(self):
        for nome, tabela in ((self.azul, AZUL), (self.vermelha, VERMELHA), (self.agua, AGUA)):
            if nome not in tabela:
                raise ValueError(f"regra desconhecida: {nome}. Opções: {list(tabela)}")

    def fruta_faz_mal(self, fruta: str, s: Situacao) -> bool:
        if fruta == "azul":
            return AZUL[self.azul](s)
        if fruta == "vermelha":
            return VERMELHA[self.vermelha](s)
        return False  # a verde é sempre segura

    def agua_consome(self, s: Situacao) -> bool:
        return AGUA[self.agua](s)
