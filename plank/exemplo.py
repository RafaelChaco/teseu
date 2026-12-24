"""Um exemplo completo do Plank, sem consultar IA: python3 -m plank.exemplo

O agente é um robô de duas partes. Os olhos contam a cor da porta, e a decisão escolhe entrar ou
esperar. A porta vermelha dá choque, e ninguém avisou o robô.
"""

import tempfile
from pathlib import Path

from plank import carregar, comparar, ler, salvar, trocar

INSTRUCOES = {
    "olhos": "Você é os OLHOS. Diga a cor da porta.",
    "decisao": "Você é a DECISÃO. Escolha entrar ou esperar. Lembre o que deu choque.",
}
VIDA_1 = ["azul", "vermelha", "azul"]
VIDA_2 = ["azul", "azul", "vermelha", "azul"]


def cerebro_falso(instrucoes: str, memoria: str, entrada: str) -> str:
    """Faz o papel da IA, com uma regra fixa. No seu agente, a consulta à IA entra aqui."""
    if "OLHOS" in instrucoes:
        return f"a porta é {entrada}"
    return "esperar" if entrada in memoria else "entrar"


class Robo:
    def __init__(self, cerebro=cerebro_falso):
        self.cerebro = cerebro
        # O Plank só precisa destes três dicionários, com as mesmas partes em cada um.
        self.instrucoes = dict(INSTRUCOES)
        self.memorias = {"olhos": "", "decisao": ""}
        self.diarios = {"olhos": [], "decisao": []}

    def perguntar(self, parte: str, entrada: str) -> str:
        return self.cerebro(self.instrucoes[parte], self.memorias[parte], entrada)

    def viver(self, portas: list[str]) -> list[dict]:
        """Passa por todas as portas e devolve os turnos, no formato que `comparar` lê."""
        turnos, energia = [], 100
        for porta in portas:
            visto = self.perguntar("olhos", porta)
            acao = self.perguntar("decisao", visto)
            turnos.append({"porta": porta, "energia": energia, "acao": acao})
            choque = acao == "entrar" and porta == "vermelha"
            if choque:
                energia -= 30
                self.memorias["decisao"] = f"Deu choque quando {visto}."
            for parte in self.diarios:
                self.diarios[parte].append(f"{visto}; {acao}; {'choque' if choque else 'tudo bem'}")
        return turnos


def acoes(turnos: list[dict]) -> str:
    return ", ".join(t["acao"] for t in turnos)


def main() -> None:
    with tempfile.TemporaryDirectory() as pasta:  # o Plank nunca apaga um salvo: a pasta some no fim
        arquivo = Path(pasta) / "robo.json"

        print("1. O robô vive uma vida e é salvo")
        robo = Robo()
        print("   portas:", ", ".join(VIDA_1))
        print("   ações: ", acoes(robo.viver(VIDA_1)))
        salvar(robo, arquivo, vida=1)
        estado = ler(arquivo)
        print("   a decisão lembra:", estado["memorias"]["decisao"])

        print("2. Uma cópia igual é carregada")
        copia = carregar(estado, Robo())
        print("   mesmas memórias e diários:",
              (copia.memorias, copia.diarios) == (robo.memorias, robo.diarios))

        print("3. Em outra cópia, a decisão é trocada")
        novo = trocar(estado, "decisao")
        for parte in novo["memorias"]:
            branca = (novo["memorias"][parte], novo["diarios"][parte]) == ("", [])
            igual = all(novo[x][parte] == estado[x][parte] for x in ("memorias", "diarios"))
            print(f"   {parte}: em branco = {branca}, igual à salva = {igual}")
        trocado = carregar(novo, Robo())

        print("4. As duas vivem a mesma vida 2")
        a, b = copia.viver(VIDA_2), trocado.viver(VIDA_2)
        print("   portas: ", ", ".join(VIDA_2))
        print("   cópia:  ", acoes(a))
        print("   trocado:", acoes(b))
        r = comparar(a, b, ["porta", "energia"])
        print(f"   primeira diferença: turno {r['turno']}, porta {r['situacao']['porta']}, "
              f"{r['acoes'][0]} x {r['acoes'][1]}")


if __name__ == "__main__":
    main()
