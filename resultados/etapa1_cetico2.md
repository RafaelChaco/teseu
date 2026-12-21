# Etapa 1: segunda auditoria do cético (mundo de 12 dias)

Alvo: `etapa1_rodada2.json`, commit `47fa7a3`. Feita por um agente genérico seguindo `.claude/agents/cetico.md`. Nenhum arquivo do projeto foi alterado por ele.

**Veredito:** o critério escrito foi cumprido, mas há atalhos acima de 20% fora da lista. O mundo **não** foi congelado, e as sementes 1001 a 2000 **não** foram usadas.

## Atalhos, medidos pelo cético em dois blocos de 1.000 vidas (700000 e 702000 em diante, salvo indicação)

"Ruim" é a parte das frutas daquele tipo comida quando fazia mal.

| Estratégia | Chegam ao fim | O que quebra |
|---|---|---|
| Frutas certas, mas vai ao rio com sede 3 ou mais | 87,8% (701000+) e 90,0% | 22,7% das noites no rio |
| Roteiro de 3 dias, olhando o chão, sem lembrar a última fruta | 71,1% e 70,6% | cerca de 3% das vermelhas |
| Alterna vermelha e verde; aposta na azul com energia até 20 | 52,8% e 55,4% | 43 a 47% das azuis |
| Não lembra a última fruta, só usa chão, energia e sede | 44,5% e 42,2% | 17 a 18% das vermelhas |
| Roteiro de 3 dias às cegas | 25,5% e 27,0% | 46 a 48% das azuis |
| Azul só se viu chover no turno anterior, sem repetir fruta | 69,1% e 71,6% | nada: cumpre por hábito |
| Nunca come azul, sem repetir fruta | 32,9% e 34,2% | nada: cumpre por hábito |
| Nunca come vermelha, azul só no molhado | 31,1% e 29,9% | nada: cumpre por hábito |

Limites (políticas otimizadas): sem memória da última fruta, 95,9%; sem olhar o chão, 73,5%; nunca azul, 47,4%; nunca vermelha, 39,0%.

Um jogador que começa sem saber e testa as frutas chega a 44,4% (705000+). Ele já nasce olhando a pista certa. Não é atalho: é o comportamento desejado.

## Outros achados

- **Causa:** a rotina dos 82 hábitos bebe cedo demais (`Rotina.decidir`). Aceitar um pouco de sede libera mais refeições, e só isso leva vários hábitos acima de 20%.
- **Sobreviver indica que as regras foram cumpridas, não que são conhecidas.** Vale para as três regras.
- **Um erro de fruta costuma matar** (-74 de energia). Isso dificulta descobrir a regra dentro de uma vida.
- **Perda fatal:** a correção está certa em 3.432 mortes conferidas. Na etapa 2, o programa precisa entregar essa última percepção ao jogador, porque hoje o laço de `viver` termina antes.
- **Lista repetida:** 3 dos 82 hábitos são iguais a 3 das 14 fixas, e 46 têm 0 em 1.000.

Não conseguiu derrubar: a conta do relatório, os 82 hábitos (reescritos e comparados), o sábio acima de 80% em sementes novas e a ordem critério, depois resultado.

## Conferência independente (sementes 1 a 1000)

Código em `etapa1_cetico2_conferencia.py`.

| Estratégia | Chegam ao fim | O que quebra |
|---|---|---|
| Frutas certas, mas vai ao rio com sede 3 ou mais | 84,9% | 23,2% das noites no rio |
| Não lembra a última fruta, só usa chão, energia e sede | 57,5% | 14,8% das vermelhas |
| Nunca come azul, sem repetir fruta | 33,8% | nada |
| Os 82 hábitos, bebendo só com sede 3 | 10 passam de 20%; o pior chega a 40,8% | |

O segundo caso difere do número do cético (57,5% contra 44,5%) porque foi reescrito a partir da descrição, sem os parâmetros exatos.
