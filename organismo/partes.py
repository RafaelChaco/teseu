"""As cinco partes: o que cada uma sabe, o que recebe e o que deve responder.

Um agente de IA, aqui, é só isto: um texto fixo que diz quem ele é (`instrucoes`),
uma entrada que muda a cada turno e uma memória que ele mesmo reescreve.

Nada neste arquivo pode entregar as regras secretas. Os testes conferem isso.
"""

from mundo.mundo import Percepcao

ORDEM = ("visao", "corpo", "planejamento", "critica", "acao")
MEMORIA_MAXIMA = 800  # letras
DIARIO_MAXIMO = 21  # ações guardadas: uma vida inteira
FALA_NO_DIARIO = 300  # letras de cada mensagem ouvida

# O que toda parte sabe. É o mesmo texto em qualquer mundo.
MUNDO = """Você é uma das cinco partes de um organismo que tenta sobreviver em um mundo pequeno. \
As partes são: visão, corpo, planejamento, crítica e ação. Cada uma só conhece o que recebe, \
a própria memória e as mensagens das outras.

O que se sabe do mundo:
- Uma vida dura 7 dias. Cada dia tem manhã, tarde e noite, com uma ação em cada turno.
- A energia vai de 0 a 100. Todo turno gasta um pouco. Com 0, o organismo morre.
- De dia, dá para comer uma fruta que esteja por perto, beber água ou esperar.
- À noite, dá para dormir no abrigo, onde não há água, ou na beira do rio, onde se bebe.
- Passar mais de 3 turnos sem beber gasta energia extra.
- A fruta verde é sempre segura, mas fraca. As outras são mais fortes.
- O mundo tem regras próprias, que ninguém contou. Elas não mudam durante a vida e podem ser \
diferentes do que parece natural. Só dá para descobri-las observando o que acontece com a \
energia depois de cada ação.
"""

PAPEIS = {
    "visao": "Você é a VISÃO. Você vê o momento do dia, a chuva, o chão e as frutas. Conte às "
             "outras partes o que vê, sem inventar nada.",
    "corpo": "Você é o CORPO. Você sente a energia, a sede e o efeito da última ação. Conte às "
             "outras partes o que sente e o que a última ação causou.",
    "planejamento": "Você é o PLANEJAMENTO. Você recebe as mensagens da visão e do corpo e propõe "
                    "uma ação. Use a memória para juntar pistas sobre as regras do mundo.",
    "critica": "Você é a CRÍTICA. Você recebe as mensagens e a proposta do planejamento. Aponte o "
               "maior risco dela ou diga que concorda. Use a memória para lembrar erros e acertos.",
    "acao": "Você é a AÇÃO. Você ouve todas as outras partes e decide o que o organismo faz.",
}

FORMATO = """Responda só com um JSON, sem mais nada, neste formato:
{%s"mensagem": "até 2 frases para as outras partes", "memoria": "sua memória atualizada"}

A memória é a única coisa que você leva para o próximo turno e para a próxima vida. O texto que \
você escrever substitui o anterior inteiro, com no máximo 800 letras. Guarde o que ajuda a \
sobreviver: o que aconteceu, em que situação, e o que você acha que isso quer dizer."""

# Com o diário, a memória deixa de ser a única coisa que a parte leva. O resto do texto é igual.
SO_MEMORIA = ("A memória é a única coisa que você leva para o próximo turno e para a próxima vida. "
              "O texto que")
MEMORIA_E_DIARIO = (
    "Você leva duas coisas para o próximo turno e para a próxima vida: a memória e o diário. O "
    f"diário se escreve sozinho e guarda as últimas {DIARIO_MAXIMO} ações: o que você percebeu, o "
    "que o organismo fez e quanto a energia mudou. A memória é você quem escreve. O texto que")


# O diário completo não corta nada. Só esta frase muda.
AS_ULTIMAS = f"guarda as últimas {DIARIO_MAXIMO} ações:"
TODAS = "guarda todas as ações de todas as suas vidas:"


def instrucoes(parte: str, com_diario: bool = False, diario_completo: bool = False) -> str:
    extra = '"acao": "uma das ações possíveis", ' if parte in ("planejamento", "acao") else ""
    texto = f"{MUNDO}\n{PAPEIS[parte]}\n\n{FORMATO % extra}"
    if com_diario:
        texto = texto.replace(SO_MEMORIA, MEMORIA_E_DIARIO)
    return texto.replace(AS_ULTIMAS, TODAS) if diario_completo else texto


def linha_do_diario(parte: str, vida: int, p: Percepcao, ditos: dict, acao: str,
                    variacao: int) -> str:
    """Uma ação no diário de uma parte: só o que ela percebeu naquele turno, sem explicar nada."""
    if parte == "visao":
        percebeu = o_que_a_visao_ve(p).split("\n", 1)[1].replace("\n", " ")
    elif parte == "corpo":
        percebeu = f"Energia: {p.energia} de 100. Turnos sem beber: {p.sede}."
    else:  # as outras três não têm sentidos: percebem o que ouviram
        percebeu = " ".join(f"{n} disse: {ditos[n][:FALA_NO_DIARIO]}" for n in ("visao", "corpo"))
    quando = o_que_a_visao_ve(p).split(".", 1)[0].lower()
    return (f"- Vida {vida}, {quando}. {percebeu} Ação: {acao}. "
            f"A energia mudou {variacao:+d}.").replace("\n", " ")


def _sim(valor: bool) -> str:
    return "sim" if valor else "não"


def o_que_a_visao_ve(p: Percepcao) -> str:
    periodo = {"manha": "manhã"}.get(p.periodo, p.periodo)
    return (f"Dia {p.dia}, {periodo}.\nEstá chovendo: {_sim(p.chovendo)}.\n"
            f"Chão molhado: {_sim(p.chao_molhado)}.\n"
            f"Frutas por perto: {', '.join(p.frutas) or 'nenhuma'}.")


def o_que_o_corpo_sente(p: Percepcao, ultima_fruta: str | None = None) -> str:
    linhas = [f"Energia: {p.energia} de 100.", f"Turnos sem beber: {p.sede}."]
    if p.ultima_acao:
        linhas.append(f"Última ação: {p.ultima_acao}. A energia mudou {p.ultima_variacao:+d}.")
    if ultima_fruta:  # só na prova, porque lá não há vida anterior para lembrar
        linhas.append(f"A última fruta que você comeu foi a {ultima_fruta}.")
    return "\n".join(linhas)
