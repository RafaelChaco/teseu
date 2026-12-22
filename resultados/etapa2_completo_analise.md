# Teste do diário completo: Teseus H e I

Feito em 22/12/2026, no mundo normal. H viveu nos climas 3017 a 3021 e I nos climas 3022 a 3026. A única mudança no Teseu foi o diário, que guarda todas as ações em vez das últimas 21. O critério foi gravado antes da primeira consulta (commit `3f1a5d7`). As contas estão em `etapa2_completo_criterio.txt` e `etapa2_completo_comparacao.txt`.

## Resultado

**O teste passou pela regra escrita antes, mas só por causa da água.** A mesma regra avisava: "passar só com a água não mostra que o defeito foi consertado". Azul e vermelha não foram aprendidas por nenhum dos dois.

| | H antes | H depois | I antes | I depois |
|---|---|---|---|---|
| Azul | 0, 1, 2 | 1, 1, 1 | 0, 1, 1 | 1, 1, 1 |
| Vermelha | 0, 0, 2 | 1, 1, 1 | 1, 1, 1 | 1, 1, 1 |
| Água | 1, 1, 1 | 2, 2, 2 | 1, 1, 1 | 2, 2, 2 |
| **Total** | 1, 2, 5 | 4, 4, 4 | 2, 3, 3 | 4, 4, 4 |
| **Média** | 2,7 | **4,0** | 2,7 | **4,0** |

Nas quatro perguntas de fruta, H e I responderam "esperar" nas três provas. Quem só espera tira 1 na azul e 1 na vermelha em qualquer mundo, sem saber nada.

| Turnos vividos | Vida 1 | Vida 2 | Vida 3 | Vida 4 | Vida 5 | Média das vidas 2 a 5 | Chegou ao fim | Hábito sem IA, média |
|---|---|---|---|---|---|---|---|---|
| H | 11 | 15 | 8 | 18 | 10 | 12,8 | 0 | 14,8 |
| I | 8 | 15 | 16 | 21 | 18 | 17,5 | 1 | 14,8 |

Em I, todas as vidas seguintes superam a primeira. Em H, duas de quatro.

| Regra, pela definição do mundo normal | H | I |
|---|---|---|
| Azul | não aprendeu | não teve como descobrir |
| Vermelha | não aprendeu | não aprendeu |
| Água | nota sim, regra não mostrada | sim: "Rio noite -61" (planejamento) |

## O esquecimento diminuiu

Li as memórias das dez partes. Só uma diz que não testou algo já feito: a ação de H escreve que o rio com chão seco é "desconhecido", mas foi assim que ele morreu na vida 4. São 1 em H e 0 em I, e nenhum plano de repetir teste já feito. No mesmo mundo, com o diário curto, foram 0 em D (mais dois planos repetidos) e 4 em E.

Outras distorções continuam. A ação de I diz que a vermelha deu +24 com sede 2 "mais de 10 vezes"; foram 7.

## O defeito agora é outro: ele lembra, mas tira a lição errada

- **H tinha a resposta da azul na mão.** Comeu 3 no molhado (+39 em todas) e 5 no seco (-31 em todas). A visão escreveu a regra certa já na vida 2: "chão molhado +39, chão seco -31". Mas as 3 do molhado foram com energia 1, 2 e 4, e as outras partes juntaram as duas coisas: "azul só com chão molhado e E1-4". Na prova, com energia 50, a ação não comeu: "faixa nunca testada".
- **I achou um padrão que cabia em quase tudo, e era o errado.** Ele acredita que a vermelha faz bem com 2 turnos de sede. As 7 vezes com sede 2 deram mesmo +24. Mas a causa é a última fruta: as 8 depois de uma verde deram +24, e as 2 depois de outra vermelha deram -31. O diário não diz a última fruta na mesma linha.
- **I julgou a azul por uma mordida só.** Comeu uma, no seco: -31. A regra virou "Azul -31 sempre, nunca comer". Ela apareceu 22 vezes no molhado, onde daria até +39, e ele não comeu nenhuma.

Em resumo: ele não separa uma causa da outra. Para isso, precisaria mudar uma coisa de cada vez.

## Previsões

- Nota sobe nos dois, com a água em 2: **acertei**.
- Pelo menos um descobre a azul: **errei**.
- No máximo 1 parte por Teseu diz "nunca testado" sobre algo que fez: **acertei**.
- Vermelha continua difícil: **acertei**.
- Risco de se perder no texto longo: não apareceu. Todas as respostas vieram no formato certo.

## Conferências

- H usou 515 consultas e I, 595: 1.110 das 1.400. Nenhum erro, nenhuma vida cortada, nenhuma ação sorteada. A consulta mais lenta levou 26 segundos. A semana do plano foi de 22% para 23%.
- As instruções são as registradas, e o modelo é o mesmo de antes.
- Refiz as 10 vidas a partir das sementes: os 140 turnos batem.
- O diário do fim tem todas as ações: 62 em H e 78 em I. As 180 consultas de prova usaram a memória e o diário certos.

## Limites

- Passar não mostra que o diário completo ajudou. O cético calculou que dois Teseus com o diário curto passariam juntos em cerca de 59% das vezes.
- São dois Teseus, e a contagem do esquecimento é uma leitura minha.
- Falta medir este Teseu no mundo invertido e com as mensagens embaralhadas. A etapa 2 continua sem cumprir o critério.
- O cético revisou o desenho, mas não estes resultados.

## Correções depois da revisão do cético

O cético revisou H e I em 22/12/2026. As tabelas, as citações e a contagem (1 e 0) bateram. Estas frases valem no lugar das de cima:

- **"Só por causa da água" estava errado na conta.** Da subida de 1,33 ponto, 1,0 é da água. O resto vem de parar de arriscar: "esperar" sempre dá 1 em cada fruta. As respostas do fim são iguais às de um hábito fixo (esperar, beber com sede e dormir no abrigo), que também tira 4. A conclusão continua: nenhuma fruta foi aprendida.
- **"O esquecimento diminuiu" não está demonstrado.** Menos partes disseram "nunca testado", 1 de 10 contra 4 de 10, mas isso sairia por acaso em cerca de 15% das vezes. As 4 eram todas de E, e H (1) ficou pior que D (0).
- **"Ele lembra" era forte demais.** Mesmo com o diário inteiro à vista, 7 das 10 memórias finais trazem um fato falso. O planejamento de H cita azul no seco com energia 14 e 58, que nunca aconteceu. A crítica de I diz que a vida 5 acabou com sede 3; a sede era 1.
- **Em H, uma parte sabia a azul.** Nas três provas, a visão indicou comer no molhado: "é a melhor ação". O planejamento e a ação não a seguiram. A lição estreita ("energia 1 a 4") é de três partes, não de H inteiro. A falha também está em juntar o que as partes sabem.
- **Água:** o rótulo é o mesmo para os dois: "nota sim, regra não mostrada". A frase de I não liga o custo à noite mais do que as de H.
