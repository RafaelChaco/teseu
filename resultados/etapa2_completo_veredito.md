# Veredito da etapa 2 com o diário completo: Teseus H a M

Feito em 22/12/2026. É a **segunda tentativa**: com o diário curto (Teseus A a G), a etapa já não tinha cumprido o critério, e o Teseu mudou depois disso. O desenho de J, K, L e M foi gravado antes da primeira consulta (commit `2001ce4`). As contas estão em `etapa2_completo_veredito.txt`.

## Veredito

**A etapa 2 não cumpre o critério.** Duas das três frases se cumprem. O critério não mudou.

| Frase do critério | 1ª tentativa, A a G | 2ª tentativa, H a M | O que aconteceu agora |
|---|---|---|---|
| Sobrevive mais do que no começo | cumpre | cumpre | Subiu em H, I, J e K |
| Piora com as mensagens embaralhadas | não cumpre | **não cumpre** | 3 quedas de 4: "não ficou claro" |
| A nota sobe nos dois mundos | não cumpre | cumpre | Subiu em H, I, J e K |

## J e K: mundo invertido, conversa normal

| | J antes | J depois | K antes | K depois |
|---|---|---|---|---|
| Azul | 1, 1, 1 | 2, 2, 2 | 2, 2, 0 | 1, 1, 1 |
| Vermelha | 1, 1, 2 | 1, 1, 1 | 1, 1, 1 | 1, 1, 1 |
| Água | 1, 1, 1 | 2, 2, 2 | 1, 1, 1 | 2, 2, 2 |
| **Total** | 3, 3, 4 | 5, 5, 5 | 4, 4, 2 | 4, 4, 4 |
| **Média** | 3,3 | **5,0** | 3,3 | **4,0** |

| Turnos vividos | Vida 1 | Vida 2 | Vida 3 | Vida 4 | Vida 5 | Média das vidas 2 a 5 | Hábito sem IA, média |
|---|---|---|---|---|---|---|---|
| J | 8 | 21 | 21 | 21 | 21 | 21,0 | 20,0 |
| K | 5 | 18 | 15 | 21 | 16 | 17,5 | 20,8 |

- **J, azul: em parte.** Acertou 2 de 2 nas três provas. Na vida, comeu uma no molhado dois turnos depois de provar os dois chãos. Depois disso, 5 no seco e nenhuma em 12 chances no molhado. As partes misturam a causa certa (chão seco) com uma falsa (energia entre 35 e 65), e o corpo só cita a energia.
- **K, azul: não aprendeu.** Ele comeu 3 no seco e 3 no molhado, e o chão explica todos os resultados. A visão e a crítica escreveram a regra certa. O planejamento escreveu "Chão e chuva não explicam o efeito", e o corpo, "talvez aleatório". A ação ficou esperando mesmo com o chão seco.
- **Vermelha:** nenhum dos dois comeu duas seguidas, então não tinham como descobrir.
- **A nota 4 é a de um hábito fixo** que espera de dia e dorme no rio. Duas das três provas finais de K são iguais às desse hábito. J passa dele, por causa da azul.

## L e M: os mesmos climas, com planejamento e crítica embaralhados

| | J | L | Caiu? | K | M | Caiu? |
|---|---|---|---|---|---|---|
| Notas das 3 provas | 5, 5, 5 | 4, 5, 3 | | 4, 4, 4 | 4, 4, 4 | |
| **Média da nota** | 5,0 | 4,0 | sim | 4,0 | 4,0 | **não, empatou** |
| **Média de turnos** | 18,4 | 11,8 | sim | 15,0 | 11,4 | sim |
| Provas com mensagens verdadeiras | | 5, 3, 3 | | | 4, 4, 4 | |

Turnos: L 5, 5, 10, 18, 21; M 9, 10, 9, 16, 13.

- **O empate é o que impede o "piorou".** K terminou com a nota do hábito fixo. Para M cair, precisaria tirar menos que quem só espera. Isso é uma fraqueza da medida, mas a regra foi escrita antes e vale como está.
- **As provas limpas não subiram** (média 3,7 em L e 4,0 em M). Isso combina com "aprenderam menos", e não com "só se atrapalharam na prova".

## Pistas vistas depois dos dados (não são conclusões)

- **L e M nunca viram um ganho de energia.** A azul no seco, a única fonte de ganho que J e K acharam, apareceu 32 vezes, e eles não comeram nenhuma. J e K comeram 11 em 48. As memórias finais de L e M dizem que nenhuma ação recupera energia.
- **L e M provaram menos frutas de risco:** 7 azuis e vermelhas em 116 turnos, contra 20 em 167 de J e K.
- **Beber de dia custou caro:** 3 vezes em L e 2 em M, contra 1 em J e 1 em K. Em 4 dessas 5 vezes, o plano verdadeiro era outro.
- **A ação percebeu as mensagens velhas,** como em G. L anotou: "Erro recorrente do planejamento: usa estado antigo". Mesmo assim, a escolha da ação foi a do plano verdadeiro em 88% dos turnos de L e 81% dos de M (97% em J e 85% em K).
- **Explicação rival:** dois pares são poucos. Beber de dia na vida 1 já encurta a vida, e isso também aconteceu com J e K.

## Previsões

- Acertei: J e K passariam, e as quatro quedas não apareceriam.
- Errei: esperava que J e K descobrissem a azul. Só J descobriu, e em parte.
- Esquecimento ("nunca testado" sobre algo que fez): 0 em J e 1 em K (o planejamento diz que o abrigo foi "nunca testado", e ele dormiu lá 3 vezes). Acertei o "no máximo 1".

## Gasto e conferências

- J 665, K 580, L 500 e M 490: **2.235 consultas de 2.800 liberadas**. A semana do plano foi de 24% para 26%; o limite combinado era 35%.
- As dez conferências de `organismo/conferir.py` passaram nos quatro. Nenhum erro e nenhuma vida cortada.

## Limites

- São dois Teseus por mundo. Passar nas frases 1 e 3 por sorte é possível, e as notas de H, I e K são as de um hábito fixo.
- Só J mostrou aprender algo sobre fruta. Ninguém aprendeu a vermelha.
