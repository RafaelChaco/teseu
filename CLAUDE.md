# O Cérebro de Teseu

Leia o `ROADMAP.md` antes de começar. Ele diz a etapa atual, o critério de pronto e as decisões já tomadas.

## Regras

- Trabalhe só na etapa atual. Só avance quando o "pronto quando" dela for cumprido.
- Nunca mude um critério para o resultado caber nele. Mostre o que aconteceu e proponha ajustes no mundo.
- Escreva o critério de sucesso antes de rodar o teste.
- Guarde todo resultado em `resultados/`, inclusive os ruins. Nunca sobrescreva um resultado antigo.
- Todo sorteio usa uma semente registrada.
- Sementes usadas para ajustar o mundo não servem para confirmar o resultado final.
- Sem chave de API e sem gasto além do plano Pro.
- As partes do Teseu (etapa 2) nunca veem os arquivos do projeto, só o que percebem.
- Código e explicações em português simples: o Rafael está aprendendo a criar agentes.

## Como trabalhamos

- Decida sozinho o que for técnico e fácil de desfazer, e conte depois.
- Pergunte só quando mudar a pergunta do projeto, um critério de sucesso ou o gasto do plano.
- Ao perguntar, use português simples, até 3 opções e a sua recomendação.
- Termine cada etapa com um resumo de até 10 linhas.
- Faça o PR e o merge a cada etapa, ou a cada bloco de trabalho fechado, com os testes passando.
- Avise quando for hora de abrir uma conversa nova: depois de um merge, ao mudar de etapa ou de experimento. Antes, deixe em "Próximo passo", no `ROADMAP.md`, tudo o que a nova conversa precisa saber.

## Comandos

```bash
python3 -m pytest                                          # testes
python3 -m mundo.relatorio --sementes 1-1000 --nome teste  # relatório
python3 site/gerar.py                                       # refaz o site
```

O código usa só a biblioteca padrão do Python. Os testes usam o `pytest`.

## Onde está cada coisa

- `README.md`: a apresentação para quem chega pelo GitHub. As imagens dele são `site/capa.png` e `site/pecas.png`
- `mundo/regras.py`: as três regras secretas
- `mundo/mundo.py`: tempo, chuva, frutas, sede e energia
- `mundo/jogadores.py`: os quatro jogadores e os atalhos
- `mundo/prova.py`: a prova que mede se alguém conhece as regras
- `mundo/relatorio.py`: roda as vidas e a prova e compara com o critério
- `organismo/`: as cinco partes (`partes.py`), a consulta à IA (`cerebro.py`), a conversa (`teseu.py`), o piloto (`piloto.py`) as 5 vidas, com ou sem diário (`vidas.py`), a comparação entre Teseus (`comparar.py`), as mensagens embaralhadas (`embaralhar.py`), a conta do critério da etapa 2 (`criterio.py`) o que o Teseu esqueceu (`esquecidos.py`) e a conferência dos dados de uma rodada (`conferir.py`)
- `organismo/prova_nova.py`: refaz a prova em Teseus salvos e diz quem "aprendeu"
- `organismo/variacao.py`: cópias iguais vivem a mesma vida, para medir quanto o Teseu varia sozinho
- `organismo/troca.py`: a primeira troca e a prova da ação sozinha
- `organismo/ordens.py`: as duas ordens de troca e a cadeira da ação, que prova uma parte sozinha
- `organismo/sem_troca.py`: a última rodada, com cópias sem troca, e a lista de quem escreveu "nunca testada"
- `plank/`: salvar, carregar, trocar e comparar agentes feitos de partes. Não importa nada do projeto. O `README.md` ensina a usar, e `exemplo.py` roda sem IA (`python3 -m plank.exemplo`)
- `organismo/salvos.py`: o Plank ligado ao Teseu
- `site/`: a página da etapa 5. O texto está em `modelo.html`, as legendas e as falas das partidas em `historia.json`, os desenhos em `desenho.js`, a rolagem e os botões em `roteiro.js`, e `gerar.py` junta tudo com as falas gravadas em `index.html` (não edite este à mão). As perguntas para a pessoa de fora estão em `perguntas.md`, e a revisão do cético, em `cetico.md`
- `site/publicar.py` e `vercel.json`: o que o Vercel roda para publicar, se for conectado a este repositório. Hoje ele está desconectado do GitHub (ver "No ar" no `ROADMAP.md`). Só a página e a capa vão ao ar, na pasta `publico/`, que não entra no git
- `.claude/agents/cetico.md`: agente que tenta derrubar as conclusões
