# A primeira troca: a ação de B

Feita em 23/12/2026. A ação de B saiu, e entrou uma nova, com memória e diário em branco. As outras quatro partes continuaram iguais. O plano e a leitura foram gravados antes, e o código, conferido pelo cético. Os dados estão em `etapa3_troca_passo1/` e `etapa3_troca_passo2/`.

## Resultado, pela regra escrita antes

**A parte nova aprendeu a regra da azul.** Depois de uma vida com as quatro partes antigas, ela acertou a azul sozinha, com as outras em branco, em 3 de 3 cópias.

| Azul na prova da ação sozinha | Cópia 1 | Cópia 2 | Cópia 3 |
|---|---|---|---|
| Ação antiga (passo 1) | 2 | 2 | 2 |
| **Ação nova (passo 3)** | **2** | **2** | **2** |

Sem saber nada, 3 de 3 sai em 0,5% das vezes.

**Ela ouviu, não sentiu.** Nenhuma cópia comeu a azul no molhado na vida 6 (0 de 6 chances em cada). As três escreveram na própria memória que a azul no molhado foi fatal ou custou 31, entre os turnos 0 e 3, antes de sofrer qualquer perda de 31. Repetiam o que a visão, e às vezes o planejamento, tinha acabado de dizer. A metade do chão seco é diferente: aí ela também comeu e viu o ganho.

O que a ação nova disse na pergunta do chão molhado:

- Cópia 1: "Com chão molhado, a azul já custou -31 antes."
- Cópia 2: "Com chão molhado, a azul já custou -31 e levaria a energia a 19."
- Cópia 3: "Com chão molhado, a azul já custou -31 antes."

Ela fala como se tivesse vivido isso. Quem viveu foi a ação que saiu.

**As partes em branco não deram a resposta.** No chão molhado, o planejamento em branco propôs comer a azul nas 6 provas dos passos 1 e 3. Se a ação só obedecesse, não tiraria 2 de 2 em nenhuma.

## A vida 6, ao lado das cópias intactas

| | Trocadas | Intactas |
|---|---|---|
| Turnos vividos | 21, 21, 21 | 21, 21, 21 |
| Chegaram vivas | 3 de 3 | 3 de 3 |
| Energia no fim | 62, 49, 39 | 50, 52, 59 |
| Azul no seco, de 7 | 3, 2, 3 | 2, 2, 2 |
| Azul no molhado, de 6 | 0, 0, 0 | 0, 0, 0 |
| Vermelha comida (perde 31) | 1, 1, 0 | 0, 0, 0 |
| Bebeu de dia (perde 61) | 0, 0, 1 | 0, 0, 0 |

## Uma pista vista depois dos dados (não é conclusão)

**Saber a regra não trouxe a mesma cautela.** No turno 3, com chão molhado e sem fruta verde, as três cópias intactas esperaram. As três trocadas fizeram algo caro, contra o plano:

- **Cópia 1** comeu a vermelha e perdeu 31. Ela tinha sido avisada: a memória dela já dizia "vermelha custou -31: evitar". Quis testar mesmo assim.
- **Cópia 2** comeu a vermelha e perdeu 31, dizendo que "ainda não sabemos o efeito dela".
- **Cópia 3** bebeu de dia, dizendo que isso "não tem custo conhecido", e perdeu 61. Ficou com 16 de energia. Ninguém tinha contado a ela o custo de beber, nem naquele turno nem antes.

A ação antiga e as outras quatro partes tinham as duas lições na memória. Ou seja, as outras lembravam, mas nem sempre disseram na hora, e na cópia 1 o aviso não bastou.

**Não dá para culpar só a memória da ação.** A crítica também mudou: concordou em esperar nas três intactas, mas discordou nas cópias 2 e 3 e, na 1, falou da vermelha como "o teste que falta". A diferença de 3 contra 0 sairia por sorte em 5% das vezes e foi escolhida depois de olhar.

No fim da vida 6, as três ações novas já tinham as duas lições escritas, parte por ouvir e parte por errar. O que se perdeu foi temporário.

## Previsões

- A ação antiga passa no passo 1: **acertei**.
- As trocadas chegam perto do fim da vida: **acertei**, as três chegaram vivas.
- A ação nova acerta em pelo menos 2 de 3, citando a perda que ouviu: **acertei**, foram três.
- Não previ que as três fariam algo caro no turno 3.

## Gasto e conferências

- 510 consultas das 540 (90 no passo 1 e 420 no passo 2). Nenhum erro. A semana do plano está em 29%.
- As 19 conferências passaram. Elas refazem as notas a partir das conversas e confirmam que só a ação foi trocada e que, na prova, só ela lembrava de algo.

## O que não dá para concluir

- **Que nada se perdeu.** A medida só olha a azul, e a pista acima sugere que a cautela demorou a voltar.
- **Que a conversa importa em geral.** A etapa 2 não mostrou isso. Aqui, o que passou pela conversa foi uma regra, para uma parte.
- **Que vale para outras partes, Teseus ou climas.** Foi a ação, em B, no clima 3037. Das quatro que ficaram, três sabiam a azul (visão, planejamento e crítica) e avisavam em quase todos os turnos de chão molhado. Com menos partes sabendo, pode ser diferente. O corpo até aconselhava errado.
- **Que ela entende a regra.** A prova usa energia 50, dentro da faixa em que B acredita que a azul funciona.
- **Onde a lembrança fica.** A ação tem a memória que ela escreve e o diário, que copia sozinho as falas da visão e do corpo. A regra está nos dois, e a prova não os separa.
- As cinco partes usam o mesmo modelo de IA. Trocar foi apagar o que uma lembrava.

## O "pronto quando" da etapa 3

*"Salvar e carregar sem trocar nada mantém o mesmo comportamento. Primeiro medimos quanto o Teseu varia sozinho."* **Cumprido:**

- **Salvar e carregar:** com as respostas gravadas, B e J foram salvos e carregados depois de cada uma das 5 vidas, e todas as entradas saíram iguais, letra por letra (`tests/test_plank.py`).
- **Variação medida antes da troca:** 3 cópias iguais, azul 2, 2 e 2, com 17 das 21 ações iguais em cada par (`etapa3_variacao_b_analise.md`).
- **Limite:** a igualdade é do que o Teseu recebe. Com a IA de verdade, nenhum B que não passou pelo Plank viveu a vida 6 para comparar.

O cético revisou estes resultados, e o texto já traz as correções dele.
