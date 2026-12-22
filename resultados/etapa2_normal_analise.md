# Teste do mundo normal: Teseus D e E

Feito em 22/12/2026. D viveu nos climas de B (3007 a 3011) e E nos de C (3012 a 3016), com as regras normais. O desenho e as previsões foram gravados antes da primeira consulta (commit `f7487f7`). Os números completos estão em `etapa2_normal_comparacao.txt`.

## Resultado

**A nota não subiu nos dois.** Em D, subiu de 3,0 para 5,0. Em E, a média ficou igual: 3,7 antes e 3,7 depois. Pela conta escrita antes, a frase "a nota da prova sobe nos dois mundos" não se cumpre. Por isso, **a etapa 2 não cumpre o critério**, qualquer que seja o resultado das mensagens embaralhadas.

| Prova no mundo normal | Azul | Vermelha | Água | Total |
|---|---|---|---|---|
| D sem memória | 1, 1, 1 | 1, 0, 2 | 1, 1, 1 | 3, 2, 4 |
| D depois | 2, 2, 2 | 1, 1, 1 | 2, 2, 2 | 5, 5, 5 |
| E sem memória | 2, 1, 2 | 1, 0, 2 | 1, 1, 1 | 4, 2, 5 |
| E depois | 2, 1, 0 | 0, 1, 1 | 2, 2, 2 | 4, 4, 3 |

| Turnos vividos | Vida 1 | Vida 2 | Vida 3 | Vida 4 | Vida 5 | Média das vidas 2 a 5 | Chegou ao fim |
|---|---|---|---|---|---|---|---|
| D | 12 | 16 | 16 | 12 | 15 | 14,8 | 0 |
| E | 7 | 7 | 20 | 14 | 16 | 14,2 | 0 |
| Hábito sem IA, climas de D | 15 | 14 | 12 | 15 | 14 | | 0 |
| Hábito sem IA, climas de E | 14 | 14 | 14 | 14 | 12 | | 0 |

A sobrevivência subiu nos dois, pela conta escrita antes. Mas uma das vidas seguintes empatou com a primeira em cada Teseu, e nenhum chegou ao fim. O hábito só come verde, bebe de dia e dorme no abrigo.

| Regra | D | E |
|---|---|---|
| Azul | em parte: provas sim, vida não | não teve como descobrir |
| Vermelha | não aprendeu | não aprendeu |
| Água | sim | sim |

## O que deu certo

- **A água foi aprendida pelos dois.** Antes, 1 em todas as provas. Depois, 2 em todas. O motivo é o certo: "o rio custa -61". No invertido, os Teseus aprendiam o contrário, então não é uma tendência fixa.
- **D descobriu a azul, com a regra contrária à do invertido.** Nas três provas, comeu no molhado porque ali "deu +39 e +11" e esperou no seco porque "já deu -31".

## O que deu errado

- **E esqueceu que comeu a azul.** Ele comeu uma só, na vida 2, no chão seco: -31. No fim dessa vida, a ação já escrevia "Azul: -31 em todas (4 vezes)". No fim da vida 4, quatro das cinco partes escreviam "azul nunca testada", e só o corpo lembrava do -31. A azul no molhado, que daria +39, apareceu 21 vezes, e ele não comeu nenhuma.
- **A subida da água em E foi comida pela azul.** A azul dele caiu de 2, 1, 2 para 2, 1, 0. As notas altas de antes eram sorte.
- **D não usou a regra da azul na vida.** Depois da descoberta, comeu só 3 de 18 no molhado e 2 de 10 no seco. Na vida 5, a visão avisou que no seco a azul "costumava custar caro". A ação comeu mesmo assim, porque "nas amostras mais recentes deu +11 e +39", e perdeu 31.
- **Ninguém entendeu a vermelha, embora os dois tenham provado os dois casos.** D comeu 6 primeiras e 3 repetidas; E, 8 e 5. Eles procuraram a causa na energia, na chuva e no chão. A ação de E desistiu: "tratar como cara ou coroa".
- **D dormiu no rio 4 vezes, mesmo sabendo do -61.** Em três delas a energia era 9, 1 e 7, e o abrigo também o mataria. Foram apostas de última chance, não esquecimento.

## Previsões

- *A nota sobe nos dois, com a água indo de 1 para 2:* a água acertou nos dois; a nota só subiu em D.
- *A vermelha é descoberta em pelo menos um:* errou.
- *A primeira vida é curta e as seguintes são mais longas:* acertou na média, não em todas.

## Conferências

- D usou 560 consultas e E, 525: 1.085 das 1.400. Nenhum erro, nenhuma vida cortada, nenhuma ação sorteada. A semana do plano foi de 20% para 21%.
- As instruções são iguais às de C, letra por letra, e o modelo é o mesmo.
- Refiz as 10 vidas a partir das sementes: os 135 turnos batem.
- As 180 consultas de prova usaram a memória certa: vazia antes, e a do fim da vida 5 depois.

## Limites

- São dois Teseus. Em E, 1 acerto a mais em 18 respostas já faria a média subir, e 1 a menos já a faria cair. O empate mostra que a subida não é garantida, e não que E piorou.
- Se eles não aprendessem nada, a sobrevivência subiria nos dois por sorte em cerca de 12% a 23% das vezes. Essa subida é uma prova fraca.
- O cético revisou o desenho, mas não estes resultados.

## Correções depois da revisão do cético

O cético revisou D e E em 22/12/2026. As contas e o veredito bateram. Quatro frases acima estavam erradas ou fortes demais. O texto original fica como estava, e estas valem no lugar:

- **"A água foi aprendida pelos dois" vale para a nota, não para a regra.** A definição pedia que alguma parte citasse dia e noite. E cita de forma indireta ("manhã beber -11 [...] noite abrigo -11"). D não mostrou isso: ligou o custo ao rio e à energia ("rio = -61 fixo, então só usar com E>70"). No mundo normal, basta saber que o rio é caro para tirar 2. Pela definição escrita antes, a água de D é "nota sim, regra não mostrada".
- **D dormiu no rio três vezes depois de saber do -61, e não quatro.** A primeira foi a descoberta. E houve esquecimento: na última, a ação disse que "o custo do rio com energia baixa ainda é desconhecido", depois de já ter perdido 61 com energia 1.
- **A subida da água em E foi comida pela azul e pela vermelha.** Somando as três provas: água +3, azul -2, vermelha -1.
- **Uma parte de E chegou perto da vermelha.** A visão escreveu que ela "pode piorar com uso repetido".
