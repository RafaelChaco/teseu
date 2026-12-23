# Quanto o Teseu B varia sozinho

Feito em 23/12/2026. O Plank salvou B no fim da vida 5 e carregou 3 cópias iguais, sem trocar nada. Cada uma viveu a vida 6 no clima 3037, soube do fim e fez 1 prova. O desenho foi gravado antes (commit `40ffa26`). Os números estão em `etapa3_variacao_b/resumo.json`; as ações iguais e o hábito sem IA foram contados à parte, a partir dele.

## Em uma frase

As cópias decidem um pouco diferente, mas chegam ao mesmo lugar: as três viveram os 21 turnos e acertaram a azul.

## Resultado

| | Cópia 1 | Cópia 2 | Cópia 3 |
|---|---|---|---|
| **Azul na prova (medida principal)** | 2 | 2 | 2 |
| Vermelha | 1 | 1 | 1 |
| Água | 2 | 1 | 1 |
| Turnos vividos | 21, vivo | 21, vivo | 21, vivo |
| Energia no fim | 50 | 52 | 59 |
| Azul no seco: comeu / por perto | 2 / 7 | 2 / 7 | 2 / 7 |
| Azul no molhado: comeu / por perto | 0 / 6 | 0 / 6 | 0 / 6 |
| A perda da azul ainda estava no diário da visão? | não | não | não |

O hábito sem IA (só come verde e dorme no rio) vive 20 turnos nesse clima e morre.

**Primeira decisão diferente** (contando do turno 0): turno 10 entre as cópias 1 e 2, e turno 4 entre a 3 e as outras duas. Nos dois casos a dúvida era comer ou não a azul no seco, com energia 75 e 66. Em cada par, 17 das 21 ações foram iguais.

## O que isso diz sobre a troca

- **Na prova, B acerta a azul de forma estável.** Contando tudo o que ele fez desde a vida 5, são 9 provas em 9 com 2 de 2: 3 antigas, 3 novas e 3 das cópias. Mesmo assim, 9 em 9 ainda permite uma falha real de até 28% das vezes. E a prova usa sempre energia 50, dentro da faixa falsa em que ele acredita (cerca de 25 a 70). No seco, a crença errada também acerta.
- **A água não serve de medida.** Nas mesmas 9 provas, ela tirou 2 em só 3. Oscila até sem viver nada.
- **Turnos vividos estão no teto.** Aqui uma troca só pode piorar esse número, nunca melhorar.
- **A regra está guardada em quatro partes.** Visão, planejamento, crítica e ação citaram a perda de 31 nas três provas novas. O corpo não sabe: diz para comer a azul pela energia. Nas 9 provas, o planejamento já propôs a resposta certa. Então, depois de uma troca, a prova normal não mostra se a parte nova sabe ou só obedece.

## Um risco que não apareceu desta vez

Eu temia que viver bem fizesse B esquecer, porque a perda no molhado sairia do diário, como em C. Ela saiu nas três cópias, e nenhuma errou. A regra continuou na memória escrita e nas falas copiadas nos diários. Foi uma vida só: C caiu três vidas depois da perda, então isto quase não testa o esquecimento.

## Previsões

- As cópias se separam antes do turno 6 nos três pares: **errei**. Em um par, foi no turno 10.
- Turnos vividos variam em 3 ou mais: **errei**. Não variaram.
- Azul 2 de 2 em pelo menos duas das três: **acertei**, foram três.

## Fatos falsos nas memórias

- A cópia 2 diz em quatro partes que o abrigo "nunca foi testado". B dormiu lá nas vidas 2 e 3. O erro já estava no corpo antes, no Teseu salvo.
- A crítica da cópia 2 diz "azul seco com 83 -31". Foi no molhado.
- O planejamento da cópia 3 diz que a azul com energia 71 "não cura". B nunca a comeu com 71.

## Gasto e conferências

- 420 consultas. Com as 270 da prova nova, são **690 das 700**. Nenhum erro, nenhuma ação sorteada, sempre o mesmo modelo. A semana do plano ficou em 28%.
- Salvar e carregar foi conferido sem IA: as cinco vidas e as três provas de B saem iguais, letra por letra.
- O cético revisou o código antes e refez a vida 6 com e sem o Plank, com respostas falsas: entradas iguais. Depois revisou estes resultados, e o texto já traz as correções dele.

## Limites

- Três cópias de um Teseu só, em um clima só. Neste clima, B viveu bem mais que nas vidas anteriores (média de 13,4 turnos). Em outro, a variação pode ser maior.
- Uma prova por cópia não separa "a vida mudou a cópia" de "a resposta oscilou".
