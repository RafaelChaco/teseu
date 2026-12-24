# O Cérebro de Teseu

[![O Teseu, uma pilha de cinco peças coloridas, a bordo do navio](site/banner.png)](https://cerebro-teseu.vercel.app/)

**[Veja a história em cerebro-teseu.vercel.app](https://cerebro-teseu.vercel.app/)**

Os gregos trocavam as tábuas do navio de Teseu conforme apodreciam. Quando não sobra nenhuma original, ainda é o mesmo navio?

Aqui, o navio é um organismo feito de **cinco agentes de IA**. Ele aprende a sobreviver em um mundo com regras secretas, e depois trocamos as peças dele. **O que fica do que ele aprendeu?**

## Como funciona

![As cinco peças: visão, planejamento, crítica, corpo e ação](site/pecas.png)

- Cada peça é um agente de IA, com a própria memória. Elas conversam, e a ação decide.
- Cada vida dura até 7 dias. O Teseu precisa comer, beber e dormir para não ficar sem energia.
- O mundo tem regras que ninguém conta a ele. Em um dos mundos, a fruta azul dá energia no chão seco e tira 31 no molhado.
- **Trocar uma peça é apagar o que ela lembra.** O modelo de IA continua o mesmo.

## O que aconteceu

São pistas, não provas. Todas são sobre a regra da fruta azul.

| O que vimos | Número | Limite |
|---|---|---|
| Ele aprende errando | Cinco Teseus acertaram 11 de 15 provas depois de cinco vidas. Antes, 3 de 15 | Um dos cinco piorou. No mundo com as regras ao contrário, só 1 de 4 acertou as três provas |
| Uma peça nova pode aprender ouvindo as antigas | A ação nova acertou em 3 de 3 cópias, sem ter comido a azul no molhado | Com outras peças, nem sempre funcionou: 5 de 12 provas |
| Ele volta a errar sem nenhuma troca nova | 3 de 3 cópias comeram a azul no molhado de novo | Não sabemos se ele esqueceu. Uma delas ainda tinha a regra anotada |

**O que ficou em aberto:** duas das quatro etapas do experimento, a 2 e a 4, não cumpriram o critério que escrevemos antes. Não mostramos que a conversa entre as peças faz diferença. O corpo nunca foi trocado, então o navio inteiro não foi testado. As outras limitações estão no fim [do site](https://cerebro-teseu.vercel.app/).

## Rode você mesmo

Você precisa do Python 3.11 ou mais novo. Os comandos abaixo não consultam IA:

```bash
python3 -m plank.exemplo
```

```bash
python3 -m mundo.relatorio --sementes 1-1000 --nome teste
```

Para os testes, instale antes o `pytest`:

```bash
python3 -m pip install pytest
```

```bash
python3 -m pytest
```

Os programas de `organismo/` que rodam vidas consultam a IA pelo Claude Code e gastam do seu plano.

## O Plank

O Plank é a ferramenta que criamos para salvar, carregar, trocar e comparar agentes feitos de partes. Ele funciona com qualquer agente, não só com o Teseu. Veja o [guia do Plank](plank/README.md).

## Onde está cada coisa

| Pasta ou arquivo | O que tem |
|---|---|
| [`site/`](site) | O código da página que conta a história |
| [`plank/`](plank) | A ferramenta, com guia e exemplo |
| [`mundo/`](mundo) | O mundo, as regras secretas e a prova |
| [`organismo/`](organismo) | As cinco peças e os experimentos |
| [`resultados/`](resultados) | Todos os resultados e conversas gravados, inclusive os ruins |
| [`tests/`](tests) | Os testes |
| [`ROADMAP.md`](ROADMAP.md) | Cada etapa, cada critério e cada decisão |

## Como foi feito

Um projeto de Rafael Chaco, para aprender a criar agentes. O Rafael definiu as perguntas, as regras e os critérios. O código foi escrito com o Claude Code, e um agente cético tentou derrubar as conclusões.

## Licença

[MIT](LICENSE). As letras usadas no site têm licença própria, em [`site/fontes/`](site/fontes).
