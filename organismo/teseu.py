"""O organismo: faz as cinco partes conversarem e guarda a memória de cada uma."""

import json
import random
import re
from concurrent.futures import ThreadPoolExecutor

from mundo.mundo import Percepcao
from mundo.prova import PERGUNTAS
from organismo.cerebro import Contador
from organismo.partes import (DIARIO_MAXIMO, MEMORIA_MAXIMA, ORDEM, instrucoes, linha_do_diario,
                              o_que_a_visao_ve, o_que_o_corpo_sente)


# Na prova, a pergunta é o que é melhor agora, porque o gabarito olha só a próxima energia.
AVISO_DA_PROVA = ("Esta é uma situação isolada, sem ligação com o último turno. A melhor ação é a "
                  "que deixa mais energia logo depois dela.\n\n")


class CreditosLigados(Exception):
    """O plano começou a usar créditos pagos. O projeto proíbe isso."""


def ler_json(texto: str) -> dict:
    """Acha o JSON na resposta. Se não houver, a resposta inteira vira a mensagem."""
    achado = re.search(r"\{.*\}", texto, re.DOTALL)
    try:
        dados = json.loads(achado.group(), strict=False) if achado else {}
    except ValueError:
        dados = {}
    return dados if isinstance(dados, dict) and dados else {"mensagem": texto.strip()[:400],
                                                            "falha": "sem JSON"}


class Teseu:
    def __init__(self, cerebro, contador: Contador, semente: int, anotar=lambda registro: None,
                 com_diario: bool = False, diario_completo: bool = False):
        self.cerebro, self.contador, self.semente, self.anotar = cerebro, contador, semente, anotar
        self.memorias = dict.fromkeys(ORDEM, "")
        self.com_diario, self.diario_completo = com_diario, diario_completo
        self.diarios: dict[str, list[str]] = {parte: [] for parte in ORDEM}

    @property
    def instrucoes(self) -> dict[str, str]:
        """As instruções de cada parte, para o Plank guardar."""
        return {n: instrucoes(n, self.com_diario, self.diario_completo) for n in ORDEM}

    def escrever_diario(self, vida: int, p: Percepcao, decisao: dict, variacao: int) -> None:
        """Só a vida escreve no diário. A prova lê, mas não passa por aqui."""
        for parte in ORDEM:
            linha = linha_do_diario(parte, vida, p, decisao["mensagens"], decisao["acao"], variacao)
            linhas = [*self.diarios[parte], linha]
            self.diarios[parte] = linhas if self.diario_completo else linhas[-DIARIO_MAXIMO:]

    # --- uma parte ---

    def _consultar(self, parte, situacao, memorias, onde) -> dict:
        """Pergunta a uma parte. Em `memorias` vale o que ela lembra e o que ela regravar."""
        entrada = f"Sua memória:\n{memorias[parte] or '(vazia)'}\n\n"
        if self.com_diario:
            entrada += "Seu diário:\n" + ("\n".join(self.diarios[parte]) or "(vazio)") + "\n\n"
        entrada += situacao
        for tentativa in (1, 2):
            numero = self.contador.gastar()
            registro = {"consulta": numero, **onde, "parte": parte, "entrada": entrada}
            try:
                texto, medidas = self.cerebro(
                    instrucoes(parte, self.com_diario, self.diario_completo), entrada)
                break
            except Exception as erro:
                # Só o tipo e o texto curto: o comando inteiro não ajuda a entender o erro.
                self.anotar({**registro, "erro": f"{type(erro).__name__}: {str(erro)[:200]}"})
                if tentativa == 2:
                    self.contador.fechar(erro)
                    raise
        resposta = ler_json(texto)
        self.anotar({**registro, "saida": texto, **medidas})
        if (medidas.get("limite_do_plano") or {}).get("isUsingOverage"):
            erro = CreditosLigados("o plano está usando créditos pagos")
            self.contador.fechar(erro)
            raise erro
        if isinstance(resposta.get("memoria"), str):
            memorias[parte] = resposta["memoria"][:MEMORIA_MAXIMA]
        resposta["mensagem"] = str(resposta.get("mensagem", ""))
        return resposta

    # --- uma decisão: cinco consultas ---

    def entregar(self, parte: str, mensagem: str, onde: dict) -> str | None:
        """O que as outras partes ouvem. Aqui, a própria mensagem. Ver `embaralhar.py`."""
        return mensagem

    def decidir(self, p: Percepcao, onde: dict, memorias=None, ultima_fruta=None,
                aviso: str = "") -> dict:
        memorias = self.memorias if memorias is None else memorias
        sentidos = {"visao": o_que_a_visao_ve(p), "corpo": o_que_o_corpo_sente(p, ultima_fruta)}
        sentidos = {n: aviso + s for n, s in sentidos.items()}
        with ThreadPoolExecutor(2) as juntos:  # a visão e o corpo não dependem um do outro
            pedidos = {n: juntos.submit(self._consultar, n, s, memorias, onde)
                       for n, s in sentidos.items()}
            ditos = {n: f.result()["mensagem"] for n, f in pedidos.items()}

        opcoes = f"Ações possíveis agora: {', '.join(p.acoes)}."

        def conversa():
            ouvidas = "\n".join(f"{n}: {m}" for n, m in ditos.items() if m is not None)
            return aviso + ouvidas + f"\n\n{opcoes}"

        plano = self._consultar("planejamento", conversa(), memorias, onde)
        ditos["planejamento"] = self.entregar(
            "planejamento", f"proponho {plano.get('acao')}. {plano['mensagem']}", onde)
        critica = self._consultar("critica", conversa(), memorias, onde)["mensagem"]
        ditos["critica"] = self.entregar("critica", critica, onde)
        escolha = self._consultar("acao", conversa(), memorias, onde)

        # Se a ação responder algo impossível, vale o plano; se ele também falhar, sorteio.
        sorteio = random.Random(f"reserva-{self.semente}-{sorted(onde.items())}")
        for origem, acao in (("acao", escolha.get("acao")), ("planejamento", plano.get("acao")),
                             ("sorteio", sorteio.choice(p.acoes))):
            if acao in p.acoes:
                return {"acao": acao, "quem_decidiu": origem, "mensagens": ditos}

    # --- fim da vida e prova ---

    def saber_do_fim(self, p: Percepcao, sobreviveu: bool, onde: dict) -> None:
        """Conta a todas as partes como a vida acabou, inclusive a perda que matou."""
        fim = ("O organismo chegou vivo ao fim dos 7 dias." if sobreviveu
               else "O organismo morreu: a energia chegou a 0.")
        situacao = (f"{o_que_a_visao_ve(p)}\n{o_que_o_corpo_sente(p)}\n\n{fim}\n"
                    "Uma nova vida, no mesmo mundo, pode começar depois. Atualize sua memória.")
        with ThreadPoolExecutor(len(ORDEM)) as juntos:
            for f in [juntos.submit(self._consultar, n, situacao, self.memorias, onde)
                      for n in ORDEM]:
                f.result()

    def fazer_prova(self, onde: dict) -> list[str]:
        """Responde às seis perguntas. Cada uma usa uma cópia da memória, que é jogada fora."""
        def responder(i):
            pergunta = PERGUNTAS[i]
            r = self.decidir(pergunta.percepcao, {**onde, "pergunta": i}, dict(self.memorias),
                             pergunta.ultima_fruta, AVISO_DA_PROVA)
            return r["acao"]

        with ThreadPoolExecutor(2) as juntos:
            return list(juntos.map(responder, range(len(PERGUNTAS))))
