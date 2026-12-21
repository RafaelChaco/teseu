# Etapa 1: auditoria do cético

Alvo: `etapa1_rodada1.json` (sementes 1 a 1000), commit `cf91f44`.
Feita por um agente genérico seguindo `.claude/agents/cetico.md`, porque o agente novo só carrega na próxima sessão. Nenhum arquivo do projeto foi alterado por ele.

**Veredito:** o critério escrito foi cumprido, mas a frase "não há atalho" caiu.

## Achados

1. **Variar as frutas basta (derruba "não há atalho").** Quem dorme no abrigo e não repete a última fruta sobrevive sem olhar o chão. As 14 fixas não têm memória, por isso não cobrem esse hábito.
2. **Duas regras, ou só uma, já rendem perto de 50% (derruba "não há atalho").** O sábio sem a regra da vermelha chega a 47,5% na rodada 1.
3. **A regra da água se resolve por hábito (enfraquece).** Dormir sempre no abrigo cumpre a regra sem conhecê-la.
4. **Pistas que somem (enfraquece).** A perda que mata não aparece inteira: o valor é cortado em zero e o jogador não percebe mais nada. O ganho é cortado em 100 de energia: isso atinge 52% das frutas vermelhas e azuis do sábio.
5. **O medroso não tem como vencer (detalhe).** Mesmo comendo verde nos 14 turnos de dia: 100 - 21×12 + 14×10 = -12.
6. **Histórico (detalhe).** O git não mostra se os números do mundo foram ajustados antes da rodada 1. Resposta do engenheiro: foram escolhidos por conta no papel; a rodada 1 foi a primeira execução do relatório.

Não conseguiu derrubar: a conta do relatório, o critério em sementes novas (500000 a 500999), a igualdade de informação entre os jogadores, o código das regras e a justiça dos mundos (nenhum dos 1.000 é impossível).

## Conferência independente (sementes 1 a 1000, mundo atual)

Todos dormem no abrigo e bebem antes da sede custar. "Fome 100" quer dizer comer em todo turno livre.

| Hábito | Chegam ao fim |
|---|---|
| Vermelha, depois azul ou verde, sem repetir, sem olhar o chão: o pior de 60 casos (vermelha > verde > azul, fome 100) | 66,0% |
| Alterna vermelha e verde, nunca azul, fome 100 | 62,3% |
| Alterna vermelha e verde, nunca azul, fome 90 | 53,5% |
| Azul só com chão molhado, repetindo vermelha: o pior de 22 casos (azul > verde > vermelha, fome 100) | 56,7% |
| Azul só com chão molhado, mais verde, fome 90 | 45,6% |

## Ajuste testado, ainda NÃO aplicado

A busca usou as sementes 500000 a 500119 e 510000 a 510399. Com 7 dias, mudando só os números, nenhum mundo testado levou os atalhos a 20% ou menos com o sábio acima de 80%. Com vidas mais longas, sim.

Candidato: 12 dias, custo do turno 14, verde 15, vermelha 50, azul 50, fruta ruim -60, chuva 23%. O resto fica igual.

| Sementes 520000 a 520999 | Chegam ao fim |
|---|---|
| Sábio | 85,1% |
| Acaso, guloso, medroso | 0% |
| Pior das 14 fixas | 0,8% |
| Pior hábito que ignora a azul | 7,1% |
| Pior hábito que ignora a vermelha | 14,5% |
| Sábio sem a regra da azul / vermelha / água | 0,6% / 13,5% / 1,9% |

As sementes 1001 a 2000 continuam sem uso, reservadas para a confirmação.
