"""O teste das mensagens embaralhadas.

O Teseu é o mesmo. Só muda a entrega das mensagens do planejamento e da crítica: quem ouve
recebe uma mensagem antiga da mesma parte, sorteada entre as que ela disse em turnos anteriores
das vidas deste Teseu. A visão e o corpo continuam verdadeiros. Memória e diário não mudam.
"""

import random

from organismo.teseu import Teseu

EMBARALHADAS = ("planejamento", "critica")


class TeseuEmbaralhado(Teseu):
    embaralhar = True  # a prova "limpa" do fim desliga isto

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.ditas: dict[str, list[str]] = {parte: [] for parte in EMBARALHADAS}

    def entregar(self, parte: str, mensagem: str, onde: dict) -> str | None:
        if not self.embaralhar:
            return mensagem
        antigas = self.ditas[parte]
        sorteio = random.Random(f"embaralhar-{self.semente}-{parte}-{sorted(onde.items())}")
        # No primeiro turno da primeira vida não há mensagem antiga: a parte fica calada.
        entregue = sorteio.choice(antigas) if antigas else None
        if onde.get("fase") == "vida":  # a prova não deixa nada para depois
            self.ditas[parte] = [*antigas, mensagem]
        return entregue
