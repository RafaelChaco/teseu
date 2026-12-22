# Repetição do diário: três Teseus lado a lado

Feito em 22/12/2026, no mundo invertido. A é o Teseu do primeiro teste do diário (climas 3001 a 3005). B (3007 a 3011) e C (3012 a 3016) são novos. O critério foi escrito antes de rodar, no `ROADMAP.md`, e aplicado por `organismo/comparar.py`. Os números completos estão em `etapa2_repeticao_comparacao.txt`, e as conversas, nas pastas `etapa2_repeticao_b/` e `etapa2_repeticao_c/`.

## Veredito, pelo critério escrito antes

| Regra | A | B | C | Se repetiu? |
|---|---|---|---|---|
| Azul | sim | em parte: provas sim, vida não | sim | **em parte** |
| Água | sim | não | sim | **em parte** |
| Vermelha: não comer duas seguidas | não comeu | não comeu | não comeu | **sim: ninguém descobriu** |
| Vida: fim em 3 de 5 ou mais | 4 | 1 | 2 | **não** |

## Provas (nota de 0 a 2 em cada regra; 3 provas antes e 3 depois)

| | Azul | Vermelha | Água | Total |
|---|---|---|---|---|
| A sem memória | 1, 0, 1 | 1, 1, 1 | 1, 1, 1 | 3, 2, 3 |
| A depois | 2, 2, 1 | 2, 2, 1 | 2, 2, 2 | 6, 6, 4 |
| B sem memória | 0, 0, 1 | 0, 1, 1 | 1, 1, 1 | 1, 2, 3 |
| B depois | 2, 2, 2 | 1, 1, 1 | 1, 1, 1 | 4, 4, 4 |
| C sem memória | 1, 2, 1 | 2, 1, 0 | 1, 1, 1 | 4, 4, 2 |
| C depois | 2, 2, 2 | 1, 1, 1 | 2, 2, 2 | 5, 5, 5 |

## Vidas (turnos vividos, de 21)

| | Vida 1 | Vida 2 | Vida 3 | Vida 4 | Vida 5 | Média | Chegou ao fim |
|---|---|---|---|---|---|---|---|
| A | 7 | 21 | 21 | 21 | 21 | 18,2 | 4 |
| B | 5 | 12 | 19 | 21 | 10 | 13,4 | 1 |
| C | 5 | 8 | 21 | 21 | 15 | 14,0 | 2 |
| Hábito nos climas de A | 21 | 21 | 21 | 20 | 21 | 20,8 | 1 |
| Hábito nos climas de B | 21 | 20 | 20 | 21 | 20 | 20,4 | 1 |
| Hábito nos climas de C | 21 | 21 | 20 | 20 | 20 | 20,4 | 0 |

O hábito não usa IA: come verde de dia, espera se não houver, e dorme no rio.

Nos três Teseus, toda vida depois da primeira foi mais longa que a primeira. Mas nenhum vive mais que o hábito.

## Azul

| Depois da descoberta: comeu / por perto | A | B | C |
|---|---|---|---|
| Seco, energia até 45 | 6 / 7 | 2 / 2 | 2 / 3 |
| Seco, energia acima de 45 | 0 / 7 | 2 / 5 | 5 / 12 |
| Molhado, energia até 45 | 0 / 2 | 1 / 6 | 0 / 2 |
| Molhado, energia acima de 45 | 0 / 14 | 1 / 3 | 0 / 16 |

- **A prova ficou mais forte que no teste A.** B e C tiraram 2 de 2 nas seis provas. A ação deu o motivo certo nas seis: a azul no molhado "custou -31" ou "deu -31". Em A, o motivo era "nunca foi testada".
- **C responde à dúvida do cético sobre a energia.** Com energia acima de 45, comeu 5 de 12 no seco e 0 de 16 no molhado.
- **C guardou a regra sem ajuda do diário.** A única perda no molhado foi na vida 2 e já tinha saído do diário. Quem a levou até o fim foi a memória livre.
- **B falhou na vida, por dois motivos diferentes:**
  - *Vida 4, energia 83:* a primeira perda no molhado tinha sido anotada como "azul de manhã -31", sem o chão. A ação comeu a azul no molhado para testar o efeito da energia. Só ao fim dessa vida as partes escreveram a regra do chão.
  - *Vida 5, energia 12:* a visão avisou que a azul no molhado "já deu -31". O planejamento e a ação apostaram mesmo assim, porque "verde só gasta e a noite leva à morte". Morreu. O corpo ainda culpava a energia, não o chão.

## O que mais deu errado

- **Voltaram a beber de dia.** A bebeu 2 vezes, B 2 e C 3. Cada uma custou 61. Das 7 vidas de B e C que acabaram em morte, 5 tiveram esse gole. Mesmo sabendo do custo, eles bebem "para testar" ou "para medir o custo".
- **B perdeu a regra da água.** Na vida 1, o corpo escreveu "Nunca beber de dia". No fim, a memória dele dizia "Água -61 com 97; efeito em baixa desconhecido". Nas três provas, a ação bebeu de dia com energia 50. No mundo, isso mataria.
- **B deixou de beber por curiosidade.** Na vida 3, com pouca energia, trocou o rio pelo abrigo para "testar". A sede custou 20 a mais no turno seguinte, e ele morreu.
- **Ninguém descobre a vermelha.** B comeu 3, C comeu 3 e A comeu 1, nunca duas seguidas. A segunda chance apareceu 5 vezes (3 em B e 2 em C), e eles recusaram todas. As notas 2 de A não se repetiram: eram acaso.

## O que a previsão acertou e errou

- Acertou: pelo menos um descobriu a azul, e a segunda vermelha não aconteceu.
- Errou: a água não se repetiu em B. E o esquecimento da perda no molhado quase não apareceu: em C, só o corpo ficou sem ela.

## O que dá para concluir

- **Sustentado:** um Teseu com diário costuma descobrir que a azul depende do chão. Os três tiraram 2 de 2 em pelo menos duas provas do fim: 8 de 9 no total, contra 1 de 9 antes de viver.
- **Não sustentado:** que ele sempre use essa regra na vida, que viva mais que um hábito simples, ou que o diário seja a causa. O Teseu sem diário foi um só.
- **O ponto fraco agora é a curiosidade.** Ele repete testes caros que já fez, porque o resultado foi esquecido, ou foi anotado com a causa errada.

## Conferências

- B usou 540 consultas e C, 555: 1.095 das 1.400. Nenhum erro, nenhum sorteio, nenhuma vida cortada, o mesmo modelo de A.
- As instruções são iguais às de A, letra por letra.
- Refiz as 10 vidas a partir das sementes: chão, frutas, energia e perdas batem.
- As provas de antes começaram vazias, e as do fim, com a memória e o diário exatos do fim da vida 5.

## Limites

- São três Teseus, todos no mundo invertido, e cada um viveu em climas diferentes.
- As 3 provas de cada Teseu saem da mesma memória. Mostram que a resposta é estável, não valem como três Teseus.
- O cético revisou o teste A, mas não estes resultados.

## Correções depois da revisão do cético

O cético revisou B e C em 22/12/2026. As contas, os vereditos e as citações bateram. Quatro frases acima estavam fortes demais. O texto original fica como estava, e estas valem no lugar:

- **"C guardou a regra sem ajuda do diário" está errado.** A linha da perda saiu do diário, mas a regra continuou lá, nas falas da visão que o diário copia: "Pela regra aprendida (chão molhado: azul dá -31)". A memória e o diário levaram a regra juntos, e o teste não separa os dois.
- **"Mesmo sabendo do custo, eles bebem" só vale para parte dos goles.** Dos quatro goles depois da primeira perda, no da vida 2 de C todas as partes sabiam. No da vida 5 de B, a crítica chamou o -61 de "dado inventado". No da vida 4 de A, a ação dizia que beber de dia "ainda não foi testado", embora duas partes tivessem o -61 na memória. No da vida 5 de C, só a visão ainda tinha o -61, e não avisou. O problema maior é a informação não chegar a quem decide.
- **O "sim" de C na água é mais fraco do que parece.** Ele levou a perda de novo um turno antes de morrer, logo antes das provas.
- **B, vida 3: a noite no abrigo só adiantou a morte.** Refazendo a vida com o rio no lugar do abrigo, ele viveria só 1 turno a mais.

A visão de C também terminou com uma regra errada, que a prova não pega: "chão seco ou chuva -> comer azul". Com chuva e chão molhado, a azul faz mal.
