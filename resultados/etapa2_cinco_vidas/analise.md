# Teste das 5 vidas: análise

Feito em 21/12/2026, mundo invertido, sementes 3002 a 3006. Números em `resumo.json`, conversas em `conversas.jsonl`. A previsão foi escrita antes, no `ROADMAP.md`.

## Prova (nota de 0 a 2 em cada regra, no mundo onde viveu)

| Prova | Azul | Vermelha | Água | Total |
|---|---|---|---|---|
| Sem memória 1 (piloto) | 1 | 1 | 1 | 3 |
| Sem memória 2 | 0 | 2 | 1 | 3 |
| Sem memória 3 | 1 | 1 | 1 | 3 |
| Depois das vidas 1 | 1 | 1 | 2 | 4 |
| Depois das vidas 2 | 1 | 1 | 2 | 4 |
| Depois das vidas 3 | 1 | 1 | 2 | 4 |

Nas 3 provas do fim ele respondeu igual: "esperar" nas cinco perguntas de dia e "dormir no rio" na de noite.

**Cuidado com a água.** Pela leitura combinada antes, 2 de 2 nas 3 provas "mostra que conhece". Mas quem responde "esperar" a tudo de dia e dorme no rio também tira 2. Além disso, na vida 6 ele voltou a beber de dia e perdeu 61. O planejamento propôs beber de dia nas 3 provas do fim, e a ação recusou porque beber "pode custar -61", sem citar dia ou noite. É medo de beber, não conhecimento firme da regra.

## Tentativas (comeu / vezes em que a fruta estava por perto)

| | Azul no seco (boa) | Azul no molhado (ruim) | Vermelha primeira (ruim) | Vermelha repetida (boa) |
|---|---|---|---|---|
| Vida 1 (piloto) | 0 / 2 | 0 / 2 | 1 / 4 | 0 / 0 |
| Vida 2 | 1 / 7 | 0 / 0 | 0 / 8 | 0 / 0 |
| Vida 3 | 1 / 6 | 0 / 7 | 0 / 13 | 0 / 0 |
| Vida 4 | 0 / 3 | 1 / 4 | 0 / 8 | 0 / 0 |
| Vida 5 | 1 / 5 | 3 / 4 | 0 / 6 | 0 / 0 |
| Vida 6 | 0 / 2 | 0 / 2 | 0 / 4 | 0 / 0 |
| **Total** | **3 / 25** | **4 / 19** | **1 / 43** | **0 / 0** |

- **Azul: tentou e não aprendeu.** As 7 tentativas mostram a regra sem exceção: 3 no seco não fizeram mal (+1, +1 e +23) e 4 no molhado custaram 31 cada. Nenhuma parte ligou a azul ao chão, nem nas mensagens nem nas memórias. Culparam a energia baixa ou a sorte ("1 chance em 3").
- **Vermelha: nem tentou.** Uma vez, no piloto. A segunda seguida nunca aconteceu.

## Vidas (turnos vividos, de 21)

| | Vida 2 | Vida 3 | Vida 4 | Vida 5 | Vida 6 | Média |
|---|---|---|---|---|---|---|
| Teseu | 14 | 21 (chegou ao fim) | 15 | 14 | 6 | 14,0 |
| Hábito fixo, sem IA: só verde, dorme no rio | 9 | 21 | 14 | 20 | 20 | 16,8 |
| Bom senso, sem IA (sábio do mundo normal) | 4 | 4 | 4 | 5 | 4 | 4,2 |
| Sábio deste mundo | 21 | 21 | 21 | 21 | 21 | 21,0 |

Viveu mais que no piloto (5 turnos), mas não mais que um hábito fixo. E a última vida foi a pior das cinco.

## Por que não aprendeu

1. **Ninguém anotou o chão.** A visão guarda o clima, a ação guarda os ganhos e perdas, e ninguém junta os dois.
2. **A memória perde o que já sabia.** Depois da vida 3, o corpo escreveu: "Regra: água só à noite no rio, nunca de dia". Depois da vida 6 sobrou: "beber de dia com energia baixa matou". Cada parte reescreve as 800 letras inteiras e o que era regra vira detalhe. Até a contagem de vidas ficou diferente em cada parte.
3. **O mundo esconde parte da pista.** A energia para em 100. Duas das três azuis boas foram comidas com 99 e mostraram só +1, em vez de +39.

## Conferências

- As 90 consultas das provas do fim começaram com a memória exata do fim da vida 6, e as 60 sem memória, com a memória vazia. Nenhuma prova deixou lembrança.
- 525 consultas de 700, nenhum erro, nenhum sorteio, mesmo modelo do piloto.
- Junto com a entrada, o Claude Code manda um texto dele (e-mail do dono da conta, aviso sobre commits, pasta vazia). Não fala do mundo nem das regras, e já era assim no piloto.

## Limites

- É um Teseu só. As 3 provas do fim partem da mesma memória, então mostram que a resposta é estável, não que outro Teseu faria igual.
- A nota do fim foi medida logo depois da pior vida.
- O agente cético não revisou este teste.
