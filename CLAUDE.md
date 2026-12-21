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

## Comandos

```bash
python3 -m pytest                                          # testes
python3 -m mundo.relatorio --sementes 1-1000 --nome teste  # relatório
```

O mundo usa só a biblioteca padrão do Python. Os testes usam o `pytest`.

## Onde está cada coisa

- `mundo/regras.py`: as três regras secretas
- `mundo/mundo.py`: tempo, chuva, frutas, sede e energia
- `mundo/jogadores.py`: os quatro jogadores, as 14 estratégias fixas e os 82 hábitos
- `mundo/relatorio.py`: roda as vidas e compara com o critério
- `.claude/agents/cetico.md`: agente que tenta derrubar as conclusões
