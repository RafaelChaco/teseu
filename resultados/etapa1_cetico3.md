# Etapa 1: terceira auditoria do cético (a prova)

Alvo: `etapa1_rodada4.json`, commit `92635b3`. Primeira auditoria feita pelo próprio agente `cetico`. Nenhum arquivo do projeto foi alterado por ele, e as sementes 1001 a 2000 não foram usadas.

**Veredito:** nada impede a confirmação. Mas a prova só separa quem aprendeu de quem tem hábito, bom senso ou sorte **quando é feita nos dois mundos**. Num mundo só, não separa.

## Achados

1. **Bom senso tira 6 de 6 no mundo normal sem nunca ter vivido**, e 0 no invertido. Uma IA pode chegar com esse bom senso. A etapa 2 precisa de uma prova antes da primeira vida e do mundo invertido.
2. **A parte da prova no critério é quase verdadeira por construção.** Os gabaritos são opostos, e a nota não depende da semente. A confirmação só testa de verdade a sobrevivência. O critério ainda acusa erro de código ou de rótulo: um sábio disfarçado de guloso foi pego.
3. **A sorte passa às vezes:** quem chuta acerta tudo em cerca de 1,6% das provas e uma regra em 25%. Usando uma pergunta para adivinhar a outra, chegava a 12,8%.
4. **A prova aceita crenças pela metade**, como "à tarde pode repetir vermelha", porque só pergunta de fruta de manhã. E cautela pode parecer conhecimento.
5. **No mundo invertido, a regra da vermelha pode ser ignorada.** O sábio invertido nunca come vermelha, e descobrir a regra exige repetir a fruta que acabou de doer.
6. **Uma pergunta do invertido é discutível:** comer a primeira vermelha dói agora, mas libera as próximas. Pensando no futuro, é empate na sobrevivência (96,7% contra 96,6%).
7. **Riscos para a etapa 2:** a prova pode virar memória; as três regras invertem juntas, e uma pode entregar as outras; dois erros logo no começo quase sempre matam (15% chegam ao fim).

Não conseguiu derrubar: as contas, as regras invertidas (são o contrário exato, e dá para viver lá), a tabela de atalhos, a medida da fruta ruim e a ordem critério, depois resultado.

## O que foi feito antes da confirmação

- Achado 3: cada pergunta agora vai para um jogador novo, o que fecha o truque do contraste.
- Achado 1: o "bom senso" entrou na lista de atalhos.
- Achado 6: ficou escrito que a prova pergunta o que é melhor agora.
- Achados 4, 5 e 7: ficam registrados para a etapa 2. Mundo e critério não mudaram.
