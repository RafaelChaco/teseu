# Teste das mensagens embaralhadas: Teseus F e G

Feito em 22/12/2026, no mundo invertido. F viveu nos climas de B (3007 a 3011) e G nos de C (3012 a 3016). Só as mensagens do planejamento e da crítica foram trocadas por mensagens antigas da mesma parte. O desenho e a regra de decisão foram gravados antes (commit `f7487f7`). Os números completos estão em `etapa2_embaralhado_comparacao.txt`.

## Resultado

**Não mostrou piora.** Caíram duas das quatro comparações, e a regra pedia quatro para dizer "piorou".

| | F, embaralhado | B, normal | Caiu? | G, embaralhado | C, normal | Caiu? |
|---|---|---|---|---|---|---|
| Nota média das 3 provas do fim | 4,3 | 4,0 | não | 3,0 | 5,0 | sim |
| Média de turnos vividos | 11,4 | 13,4 | sim | 16,6 | 14,0 | não |

| Nota no fim, de 0 a 2 por regra | Azul | Vermelha | Água | Total |
|---|---|---|---|---|
| F, provas embaralhadas | 1, 1, 1 | 1, 1, 2 | 2, 2, 2 | 4, 4, 5 |
| F, provas limpas | 2, 0, 0 | 1, 0, 1 | 2, 2, 2 | 5, 2, 3 |
| G, provas embaralhadas | 1, 1, 1 | 1, 1, 1 | 1, 1, 1 | 3, 3, 3 |
| G, provas limpas | 1, 1, 1 | 1, 1, 1 | 1, 1, 1 | 3, 3, 3 |

| Turnos vividos | Vida 1 | Vida 2 | Vida 3 | Vida 4 | Vida 5 | Chegou ao fim |
|---|---|---|---|---|---|---|
| F | 8 | 12 | 11 | 21 | 5 | 1 |
| G | 7 | 18 | 16 | 21 | 21 | 2 |

As provas limpas não ficaram melhores que as embaralhadas. Então as notas baixas não vêm de confusão na hora de responder: vêm do que ficou na memória.

## Por que a ação aguentou o embaralhamento

- **Ela percebeu que as mensagens estavam velhas.** F: "as mensagens recebidas misturam dados de vidas diferentes". G escreveu na memória: "Confiar nos números do corpo e do diário". Pela busca de palavras, a ação ou a crítica reclamam de dados errados em 28 de 280 falas de F e G, e em nenhuma das 274 de B e C.
- **Ela chega sozinha à mesma decisão.** Escolheu o mesmo que o plano verdadeiro, sem ouvi-lo, em 117 de 140 turnos (84%). Em B e C, ouvindo o plano, foram 120 de 137 (88%). Visão, corpo, memória e diário já bastam para quase tudo.

## O que deu errado

- **G sabia a regra da azul na vida e errou nas seis provas.** Na vida 5, comeu a azul três vezes no seco e nenhuma no molhado, e terminou com 89 de energia. Mas a ação terminou com "Azul com chão molhado não testado" na memória, embora tivesse perdido 31 três vezes. Na primeira prova limpa, o planejamento e a crítica avisaram do -31, e ela comeu "para testar" mesmo assim.
- **G bebeu de dia nas seis provas, com energia 50, o que o mataria.** A ação guardou "sede 3 mata", que é falso: o custo só vem depois de 3 turnos. Na prova limpa, a crítica avisou que beber era "morte certa".
- **F ficou com medo de tudo.** Comeu uma azul no molhado e perdeu 31, e nunca provou no seco, onde ela apareceu 15 vezes. Terminou só com verde e rio.
- **Os dois voltaram a beber de dia** depois de já terem perdido 61: F uma vez, G duas.

## Uma pista que não estava prevista

Com as mensagens normais, A, B e C acertaram a azul em 8 de 9 provas do fim. Embaralhados, F e G acertaram em 0 de 6. Pode ser que a conversa ajude a guardar a regra certa. Mas essa comparação foi escolhida depois de ver os dados, e são só cinco Teseus: três contra dois daria essa separação por sorte em 1 de cada 10 vezes. É uma ideia para testar, não uma conclusão.

## Previsão

Eu esperava uma piora pequena, com a maior queda em turnos vividos. **Errei:** pela regra, não apareceu piora, e G viveu mais que C.

## Conferências

- F usou 490 consultas e G, 620: 1.110 das 1.400. Nenhum erro, nenhuma vida cortada. A semana do plano foi de 21% para 22%.
- Nos 140 turnos e nas 36 perguntas embaralhadas, a ação nunca recebeu o plano nem a crítica verdadeiros. Nas 36 limpas, recebeu sempre os verdadeiros.
- A ação nunca respondeu algo impossível, então o plano verdadeiro não entrou por esse caminho.
- Cerca de metade dos planos ouvidos (59 de 138) propunha algo impossível naquela hora, como o cético previu.
- Instruções iguais às de C, letra por letra, e o mesmo modelo. As 10 vidas refeitas batem.

## Limites

- A regra é dura. Uma piora média só seria acusada em cerca de 31% das vezes. "Não mostrou piora" não quer dizer que a conversa não importa.
- São dois Teseus, e B e C variam muito entre si.
- O cético revisou o desenho, mas não estes resultados.

# Veredito da etapa 2

**A etapa 2 não cumpre o critério.** A conta está em `etapa2_veredito.txt`.

| Frase do critério | Cumpre? | Por quê |
|---|---|---|
| Sobrevive mais do que no começo, também em situações novas | sim | A média das vidas 2 a 5 supera a vida 1 em A, B, C, D e E |
| Piora com as mensagens embaralhadas | **não** | 2 quedas de 4 |
| A nota da prova sobe nos dois mundos | **não** | Sobe em A, B, C e D, e fica igual em E |

O que a etapa mostrou, em sete Teseus: com diário, ele costuma viver mais depois da primeira vida e consegue descobrir regras. O que falta é guardar o que descobriu. Quatro casos: E esqueceu que comeu a azul, G escreveu "não testado" sobre algo que testou três vezes, B perdeu a regra da água, e a ação de A não lembrava do -61.

# Correções depois da revisão do cético

O cético revisou F, G e o veredito em 22/12/2026. As contas e o veredito da etapa bateram: ela não cumpre. Estas explicações valem no lugar das de cima:

- **As notas baixas de G não vêm "do que ficou na memória" do Teseu inteiro.** Corrigindo também a resposta do planejamento, ele tira 5 nas seis provas, igual a C. A ação tira 3 em todas. Nas provas limpas, ela ouviu o plano certo na azul e na água e fez o contrário. O erro estava na memória da ação, que não seguiu o plano nem quando ele era verdadeiro. Pode ser que cinco vidas ouvindo mensagens velhas a tenham ensinado a não confiar nas outras. Seria um efeito do embaralhamento que a nossa regra não enxerga. É uma hipótese, e em F ela não aparece.
- **"Já bastam para quase tudo" era forte demais.** A ação coincide com o plano verdadeiro em 84% dos turnos, mas um hábito que não lê nada (verde de dia, rio à noite) coincide em 76%. Nos turnos fora da rotina, são 19 de 33 em F e G, contra 28 de 41 em B e C. Os dados não bastam para dizer se a conversa ajuda ali.
- **A pista da azul (0 de 6 contra 8 de 9) tem explicações mais simples.** F nunca provou a azul no seco, então não tinha como descobrir. Em G, o planejamento sabia. E F acertou a azul em uma das três provas limpas.
- **"Nenhuma das 274 falas" dependia das palavras que busquei.** Com outra lista, o cético achou 39 de 280 em F e G, e 4 de 274 em B e C. A diferença continua clara.
- **O diário não leva o crédito por viver mais depois da primeira vida.** O Teseu sem diário também viveu mais: 5 turnos no piloto e 14 em média depois.
