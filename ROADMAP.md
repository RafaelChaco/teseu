# Roadmap: O Cérebro de Teseu

Um organismo feito de cinco agentes de IA aprende a sobreviver num mundo com regras secretas. Depois, as partes são trocadas uma a uma, até não sobrar nenhuma original.

**Pergunta:** o que permanece daquilo que ele aprendeu?

**Etapa atual:** 1. O mundo

## Regras do projeto

1. Só avançamos quando o "pronto quando" da etapa atual for cumprido.
2. Nada de gasto além do plano Pro: sem chave de API e com os créditos de uso desligados.
3. As partes do Teseu nunca têm acesso aos arquivos do projeto. Elas recebem só o que percebem, a própria memória e as mensagens das outras partes.
4. Todo resultado é guardado, inclusive o que contraria a hipótese.
5. O critério de sucesso é escrito antes de rodar o teste, não depois.
6. Todo sorteio usa uma semente registrada, para o mundo poder ser repetido igual.

## Quem faz o quê

| Quem | Papel | Entra na etapa |
|---|---|---|
| Rafael | Define as perguntas, as regras do mundo e o que conta como resultado | 1 |
| Sessão do Claude Code | É o engenheiro: programa e testa | 1 |
| Agente cético | Tenta derrubar cada conclusão. Lê e roda testes, mas não altera o código | 1 |
| Cinco partes do Teseu | Visão, corpo, planejamento, ação e crítica. São o objeto do estudo | 2 |
| Agente visual | Ajuda com o site e o vídeo | 5 |

## Etapas

### 1. O mundo (sem IA dentro da simulação)

- [x] Mundo pequeno com dias, noites, chuva, frutas, água, abrigo e energia
- [x] Três regras secretas, fáceis de ligar, desligar e trocar
- [x] Quatro jogadores simples, feitos só com código:
  - **Acaso:** escolhe qualquer ação
  - **Guloso:** come tudo o que encontra quando tem fome
  - **Medroso:** evita sempre a fruta azul e a vermelha
  - **Sábio:** conhece as três regras
- [x] Relatório com muitas vidas de cada jogador

**Pronto quando** (definido em 21/12/2026, antes de rodar), em 1.000 vidas de cada um:

- o sábio chega ao fim em pelo menos 80% das vidas;
- o acaso, o guloso e o medroso, em no máximo 20%;
- cada uma das 14 estratégias fixas simples, em no máximo 20%. Elas são todas as combinações de frutas aceitas (verde, vermelha, azul) com um lugar fixo para dormir (abrigo ou rio): 7 × 2 = 14;
- cada um dos 82 hábitos que o cético revelou, em no máximo 20% (acrescentado em 21/12/2026, antes de rodar o mundo de 12 dias). Todos dormem no abrigo e têm uma ordem fixa de preferência entre as frutas:
  - 60 que nunca olham o chão, repetindo ou não a última fruta;
  - 22 que só comem azul com o chão molhado, mas repetem a vermelha.

Se o mundo precisar de ajuste, o critério não muda, e o resultado final é confirmado em 1.000 mundos novos, com sementes que não foram usadas no ajuste.

Medida extra, fora do critério: o sábio sem uma das regras de cada vez. Se ele sobreviver igual, aquela regra não está servindo para nada.

Por que quatro jogadores: na versão do labirinto, uma regra fixa resolvia 82% dos mapas, e a tarefa era fácil demais para exigir aprendizado. O sábio mostra que o mundo é justo, e os outros três mostram que não há atalho.

### 2. O organismo

- [ ] Confirmar se o programa consegue consultar as partes de dentro da nuvem. Se não conseguir, rodar no computador
- [ ] Criar as cinco partes, cada uma com sua percepção e seu arquivo de memória
- [ ] Rodar o piloto com 1 vida: até 36 decisões × 5 partes = 180 consultas
- [ ] Medir quanto do limite do plano o piloto gastou, antes de rodar mais, e definir o tamanho dos próximos testes
- [ ] Além da sobrevivência, medir os acertos de cada regra, decisão por decisão, e comparar com a primeira vida
- [ ] Comparar com mensagens embaralhadas e com um agente sozinho

**Pronto quando:** o Teseu sobrevive mais do que no começo, também em situações novas, e piora com as mensagens embaralhadas.

### 3. A primeira troca

- [ ] Plank salva o organismo inteiro
- [ ] Plank troca uma parte, que entra com a memória em branco
- [ ] Plank compara duas versões e mostra a primeira decisão diferente

**Pronto quando:** salvar e carregar sem trocar nada mantém o mesmo comportamento. Como agentes de IA podem responder diferente à mesma situação, primeiro medimos quanto o Teseu varia sozinho.

### 4. O navio inteiro

- [ ] Trocar as cinco partes, medindo logo após a troca e depois da convivência
- [ ] Comparar: intacto, troca gradual, troca total, conversa embaralhada e agente sozinho
- [ ] Repetir em outras ordens de troca e em outros mundos, até onde o limite do plano permitir
- [ ] Teste da superstição: a fruta azul passa a ser sempre segura. O costume continua?

**Pronto quando:** o cético não conseguir explicar o resultado por sorte, vazamento das regras ou erro no código.

### 5. O laboratório

- [ ] Site com dois organismos lado a lado, em partidas gravadas
- [ ] Plank documentado para outra pessoa usar
- [ ] Vídeo curto, texto final e publicação no LinkedIn

**Pronto quando:** alguém de fora entender a história sem explicação.

## Regras secretas

| Elemento | Regra |
|---|---|
| Fruta azul | Só é segura se choveu em algum dos 3 turnos anteriores |
| Fruta vermelha | Dá energia, mas faz mal se a última fruta comida também foi vermelha. Comer outra no meio zera a conta |
| Água | À noite, ficar perto dela consome energia |

"Fazer mal" tira bastante energia, mas não mata na hora.

## O que não é secreto

- Uma vida dura 12 dias com manhã, tarde e noite: 36 decisões. A duração é ajustável
- A fruta verde é sempre segura, mas fraca
- Existe sede. À noite, o abrigo protege, mas não tem água. Na beira do rio dá para beber e poupar um turno do dia seguinte
- As regras precisam ser descobríveis, com pistas que não as explicam:
  - o chão fica visivelmente molhado durante os mesmos 3 turnos em que a fruta azul é segura
  - toda perda ou ganho de energia aparece para o jogador logo depois da ação que causou, inclusive a perda que mata

**Limite conhecido:** a regra da água se resolve dormindo sempre no abrigo. Por isso, sobreviver não prova que o Teseu descobriu essa regra.

## Em aberto

- Etapa 1: a rodada 2 (12 dias) cumpriu o critério, mas o cético achou atalhos acima de 20% fora da lista (`resultados/etapa1_cetico2.md`). O mundo não foi congelado. Falta decidir o que conta como atalho e se o mundo muda
- Quantas vidas e quantos mundos cabem no plano
- Se o nome Plank está livre no PyPI e no GitHub

## Para depois

- BabelBench: as melhores formas de um agente ensinar outro
- Engenharia biomédica, começando pela parte que sente o corpo

## Diário de decisões

| Data | Decisão |
|---|---|
| 21/12/2026 | O labirinto sai e entra o mundo com regras secretas |
| 21/12/2026 | Projeto construído com agentes prontos, no Claude Code na nuvem, dentro do plano Pro |
| 21/12/2026 | Regras da etapa 1 definidas com precisão. Entram a fruta verde, a sede e a escolha entre abrigo e rio à noite |
| 21/12/2026 | As regras precisam ser descobríveis: chão molhado visível e variação de energia mostrada após cada ação |
| 21/12/2026 | Critério da etapa 1 fixado antes de rodar: 80% para o sábio e 20% para os outros três e para as 14 estratégias fixas |
| 21/12/2026 | Depois de qualquer ajuste, a confirmação usa 1.000 sementes novas |
| 21/12/2026 | A rodada 1 (7 dias) cumpriu o critério, mas o cético achou atalhos de até 66%. O mundo passa a 12 dias, com novos valores de energia, e os 82 hábitos entram no critério |
| 21/12/2026 | A regra da água se resolve dormindo sempre no abrigo. Sobreviver não prova que ela foi descoberta |
| 21/12/2026 | Na etapa 2, medir também os acertos de cada regra, decisão por decisão, comparando com a primeira vida |
| 21/12/2026 | O piloto da etapa 2 começa com 1 vida (até 180 consultas), para medir o gasto antes de rodar mais |
| 21/12/2026 | O mundo só é congelado se o cético não achar atalho acima de 20%. Depois disso, a confirmação roda uma única vez nas sementes 1001 a 2000 |
| 21/12/2026 | Segunda auditoria: atalhos acima de 20%. Como combinado, o trabalho parou, sem novo ajuste e sem usar as sementes 1001 a 2000 |
