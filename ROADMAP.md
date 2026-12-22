# Roadmap: O Cérebro de Teseu

Um organismo feito de cinco agentes de IA aprende a sobreviver num mundo com regras secretas. Depois, as partes são trocadas uma a uma, até não sobrar nenhuma original.

**Pergunta:** o que permanece daquilo que ele aprendeu?

**Etapa atual:** 2. O organismo

## Próximo passo

A repetição do diário terminou (`resultados/etapa2_repeticao_analise.md`). A descoberta da azul se repetiu em parte: C cumpriu tudo, e B acertou as provas, mas não usou a regra na vida. Falta o Rafael escolher o próximo teste. Até lá, não rodar novas consultas.

- **A (recomendada):** dois Teseus novos com diário no mundo normal. O critério da etapa pede os dois mundos, e isso mostra se eles aprendem a regra contrária ou se só têm uma tendência. Até 1.400 consultas.
- **B:** dois Teseus novos com diário e com as mensagens embaralhadas, no mundo invertido. Agora há com o que comparar: 8 de 9 provas com 2 de 2 na azul. Até 1.400 consultas.
- **C:** mudar o Teseu para ele parar de repetir testes caros, por exemplo guardando no diário a pior perda de cada ação. Deixa de ser o mesmo Teseu, e as comparações recomeçam. Até 1.400 consultas.

O que já existe: `organismo/vidas.py --diario --sementes X-Y` roda um Teseu, e `organismo/comparar.py` compara vários. Falta programar: o mundo como opção (A, hoje fixo no invertido nos dois programas), o embaralhamento (B) ou o diário novo (C). Escrever a previsão antes de rodar. No mundo normal, o bom senso já acerta muito: comparar sempre com as 3 provas sem memória. Próximas sementes livres: 3017 em diante.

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
- [x] Prova curta, com situações prontas, e uma versão invertida de cada regra

**Pronto quando** (critério novo, definido pelo Rafael em 21/12/2026, antes de rodar):

- em 1.000 vidas de cada um, o sábio chega ao fim em pelo menos 80%, e o acaso, o guloso e o medroso em no máximo 20%;
- na prova, o sábio de cada mundo (normal e invertido) acerta tudo;
- na prova, cada atalho falha na regra que ignora.

A confirmação roda uma única vez, nas sementes 1001 a 2000. Atalhos que sobrevivem deixam de ser problema.

**O que "falha na regra que ignora" quer dizer:**

- quem é **cego** à pista da regra (não olha o chão, não lembra a última fruta ou vai ao rio de dia e de noite) erra pelo menos uma pergunta dela nos dois mundos;
- quem cumpre a regra **por hábito** (por exemplo, dorme sempre no abrigo) pode acertar no mundo normal, mas erra no invertido.

**Resultado: etapa fechada em 21/12/2026.** Confirmação única nas sementes 1001 a 2000 (`resultados/etapa1_confirmacao.json`): sábio 98,5%; acaso, guloso e medroso 0%; na prova, cada sábio acertou tudo no seu mundo, e todos os atalhos erraram a regra que ignoram.

**O que esse resultado não prova:** a nota da prova não depende da semente, então a confirmação testou de verdade só a sobrevivência. E um jogador só com bom senso, que nunca viveu, tira 6 de 6 no mundo normal e 0 de 6 no invertido. A prova só mostra aprendizado quando é feita nos dois mundos (`resultados/etapa1_cetico3.md`).

**Por que o critério mudou:** o antigo exigia também que 14 estratégias fixas e 82 hábitos ficassem em no máximo 20%. Ele foi cumprido nas rodadas 1 e 2, mas nas duas o cético achou atalhos fora da lista. Sempre pode existir outro atalho, e sobreviver mostra que as regras foram cumpridas, não que são conhecidas. Por isso, quem mede o aprendizado agora é a prova, e a sobrevivência só mostra se o mundo é justo. A mudança aumenta a exigência sobre o que conta como aprender, mas deixa de exigir que atalhos morram.

Por que quatro jogadores: na versão do labirinto, uma regra fixa resolvia 82% dos mapas, e a tarefa era fácil demais para exigir aprendizado. O sábio mostra que o mundo é justo, e os outros três mostram que não basta agir de qualquer jeito.

### 2. O organismo

- [x] Confirmar se o programa consegue consultar as partes de dentro da nuvem. Se não conseguir, rodar no computador
- [x] Criar as cinco partes, cada uma com sua percepção e seu arquivo de memória
- [x] Rodar o piloto no mundo invertido, com até 170 consultas: prova antes (6 perguntas × 5 partes = 30), 1 vida (até 21 decisões × 5 = 105), aviso do fim da vida (5) e prova depois (30)
- [x] Medir quanto do limite do plano o piloto gastou, antes de rodar mais
- [ ] Definir o tamanho dos próximos testes
- [ ] Além da sobrevivência, medir os acertos de cada regra, decisão por decisão, e comparar com a primeira vida
- [ ] Comparar com mensagens embaralhadas e com um agente sozinho

- [ ] Um Teseu vive no mundo invertido e outro no normal. O normal fica para depois do piloto

**Pronto quando** (critério aprovado pelo Rafael em 21/12/2026, antes de rodar):

- o Teseu sobrevive mais do que no começo, também em situações novas;
- piora com as mensagens embaralhadas;
- a nota da prova sobe em relação à feita antes da primeira vida, nos dois mundos.

O piloto não decide o critério: ele serve para medir o gasto. Depois dele, o trabalho para e o gasto é mostrado antes de rodar mais.

**Resultado do piloto** (21/12/2026, semente 3001, `resultados/etapa2_piloto/`):

- **Gasto:** 91 consultas das 170 aprovadas (1 de teste e 90 do piloto). O uso do plano mostrado antes e depois foi o mesmo, 28% da janela de 5 horas e 16% da semana, então o gasto ficou abaixo da precisão de 1 ponto. Créditos pagos desligados.
- **Vida:** morreu no 5º turno de 21. O bom senso, sem IA, morre por volta do 4º.
- **Prova no mundo onde viveu (invertido):** de 3 para 4 de 6. Acertou as duas da água, que ele de fato sentiu na vida. Na azul e na vermelha, trocou "sempre come" por "nunca come": isso é cautela, não conhecimento, e a nota fica igual.
- **Limite:** é uma vida só, e a IA pode responder diferente a cada vez. Não prova aprendizado.

**Teste das 5 vidas** (opção A, aprovada pelo Rafael em 21/12/2026; tudo abaixo foi escrito antes de rodar):

- O mesmo Teseu do piloto, com a memória que já tem, vive mais 5 vidas no mundo invertido (sementes 3002 a 3006). No fim, faz a prova 3 vezes.
- Um Teseu sem memória repete a prova mais 2 vezes. Com a do piloto, são 3 antes e 3 depois.
- As provas usam uma cópia das memórias. O programa confere depois de cada uma que nada mudou.
- Contamos quantas vezes ele teve a fruta por perto e quantas comeu: azul com chão seco ou molhado, vermelha primeira ou repetida.

*Como vamos ler o resultado* (não muda o critério da etapa):

- **Mostra que conhece uma regra:** acerta as duas perguntas dela nas 3 provas do fim, e o Teseu sem memória não faz isso. Em 2 das 3, é só um indício.
- **Nem tentou:** não experimentou a fruta nas duas situações, contando o piloto. Se errar a regra, foi por falta de experiência.
- **Tentou e não aprendeu:** experimentou nas duas situações e mesmo assim errou.
- Nota 1 de 2 em uma fruta não conta como conhecimento: comer sempre ou nunca comer também dá 1.

*O que se espera ver:*

- Água: certa nas 3 provas do fim (ele já sentiu essa regra no piloto).
- Azul e vermelha: pouca experiência, porque a memória do piloto manda evitar as frutas fortes. A vermelha repetida deve ser a mais rara, porque a primeira sempre faz mal. A nota nelas deve ficar perto de 1 de 2.
- Vida: mais longa que os 5 turnos do piloto na média, mas sem chegar ao fim na maioria.

**Resultado das 5 vidas** (`resultados/etapa2_cinco_vidas/analise.md`):

- **Prova:** de 3, 3 e 3 sem memória para 4, 4 e 4 depois, de 6. O ponto a mais veio da água, mas ele respondeu "esperar" a tudo de dia, e isso também dá 2 na água. Não prova conhecimento.
- **Azul:** tentou 7 vezes, 3 no seco e 4 no molhado, sempre com o efeito que a regra manda. Não ligou a fruta ao chão.
- **Vermelha:** nem tentou. Uma vez no piloto e nenhuma nas 39 vezes em que ela apareceu nas 5 vidas.
- **Vida:** 14 turnos em média (14, 21, 15, 14 e 6), contra 5 no piloto. Um hábito fixo, sem IA, faz 16,8 nos mesmos climas.
- **Gasto:** 525 consultas. O uso da janela de 5 horas foi de 1% para 3%, e o da semana ficou em 17%.
- **A etapa continua aberta:** o critério não foi cumprido.

**Teste do diário** (escolhido pelo Rafael em 22/12/2026; tudo abaixo foi escrito antes de rodar):

- Cada parte ganha um diário das últimas 21 ações, escrito pelo programa: o que ela percebeu, o que o organismo fez e quanto a energia mudou. Não há dica nem explicação. A visão lê sobre o chão, o corpo sobre a energia e a sede, e as outras três leem o que ouviram dos dois. A memória livre continua. O diário passa de uma vida para a outra.
- Um Teseu novo, sem memória, vive as vidas 1 a 5 no mundo invertido, nas sementes 3001 a 3005. São os mesmos climas em que o Teseu sem diário viveu as vidas 1 a 5, então dá para comparar vida a vida.
- Prova 3 vezes antes e 3 vezes depois. A de antes é repetida porque as instruções mudaram em uma frase. As provas leem uma cópia e não deixam lembranças.
- Se ele viver quase tudo, a última vida é cortada para não passar de 700 consultas.

*Como vamos ler o resultado* (não muda o critério da etapa):

- **Azul e vermelha:** mostra que conhece quem acerta as duas perguntas da regra nas 3 provas do fim, sem que o Teseu sem memória faça isso. Em 2 das 3, é só um indício. Nota 1 é comer sempre ou nunca.
- **Água, com exigência maior que no teste anterior:** além de 2 de 2 nas 3 provas, alguma parte precisa dizer, na prova ou na memória final, que a diferença está no dia e na noite. Sem isso, pode ser só o costume de esperar, que também dá 2.
- **Nem tentou** ou **tentou e não aprendeu:** como no teste anterior, pela contagem de cada fruta em cada situação.
- **O diário ajudou:** a azul passa a 2 de 2 em pelo menos 2 das 3 provas do fim, ou alguma parte escreve que a azul depende do chão. Se ele tentar a azul no seco e no molhado e nada disso acontecer, o diário não bastou.

*O que se espera ver:*

- Azul: se ele comer nos dois chãos, a visão deve notar a ligação, porque agora as duas coisas estão na mesma linha dela.
- Vermelha: continua sem a segunda seguida, porque a primeira sempre faz mal. Nota perto de 1.
- Água: 2 de 2, agora com dia e noite na explicação.
- Vida: média maior que os 13,8 turnos das vidas 1 a 5 do Teseu sem diário (5, 14, 21, 15 e 14). O hábito fixo sem IA faz 14,6 nesses climas.

**Resultado do diário** (`resultados/etapa2_diario/analise.md`):

- **Prova:** de 3, 2 e 3 sem memória para 6, 6 e 4 depois, de 6.
- **Azul:** 2 de 2 em 2 das 3 provas, e a visão escreveu que ela depende do chão. Depois da descoberta, comeu 6 de 14 vezes no seco e 0 de 16 no molhado. Na 3ª prova errou porque a única perda já tinha saído do diário, e três partes escreveram que o molhado "não foi testado".
- **Água:** 2 de 2 nas 3 provas, citando dia e noite.
- **Vermelha:** nem tentou a segunda. A nota 2 em duas provas foi acaso.
- **Vida:** 18,2 turnos em média (7, 21, 21, 21 e 21), contra 13,8 sem diário e 14,6 do hábito fixo, nos mesmos climas.
- **Gasto:** 660 consultas. A janela de 5 horas foi de 4% para 6%, e a semana, de 17% para 18%.
- **A etapa continua aberta:** faltam o mundo normal, as mensagens embaralhadas e repetir com outro Teseu.

**Revisão do cético** (`resultados/etapa2_diario_cetico.md`): o teste do diário é válido. Mas a nota da azul pode vir de cautela, boa parte do "0 de 16 no molhado" se explica pela energia alta, e o hábito fixo da comparação era fraco.

**Repetição do diário** (pedida pelo Rafael em 22/12/2026; tudo abaixo foi escrito antes de rodar):

- Dois Teseus novos, B e C, no mundo invertido. O Teseu A é o do teste do diário. B vive nos climas 3007 a 3011 e C nos climas 3012 a 3016. As sementes foram escolhidas só pela ordem.
- Nada muda no Teseu: mesmas instruções, mesmo diário de 21 ações, mesmo modelo, mesma prova 3 vezes antes e 3 depois. Um teste automático confere as instruções e o tamanho do diário.
- Até 700 consultas cada um. Se não couber tudo, a última vida é cortada. Vida cortada aparece como "cortada" e fica fora da média e da conta de quem chegou ao fim.

*O que conta como "se repetiu"* (não muda o critério da etapa):

- **Azul** (definido pelo Rafael): 2 de 2 em pelo menos duas das três provas do fim **e**, na vida, comer no seco e evitar no molhado depois de descobrir. Para não haver dúvida na conta:
  - "Descobrir" é o momento em que ele já comeu a azul nos dois chãos, com o efeito de cada um.
  - "Comer no seco e evitar no molhado" é, dali em diante, comer pelo menos 2 vezes no seco e nenhuma no molhado.
  - Se só uma das duas partes acontecer, é "em parte". Se ele nunca comer nos dois chãos, é "não teve como descobrir", mesmo com nota 2, e não conta como repetição.
- **Água:** 2 de 2 nas três provas do fim, e alguma parte cita dia e noite. Quer dizer só "aprendeu que beber de dia custa caro e o rio à noite não". Contamos também quantas vezes ele voltou a beber de dia depois da primeira perda.
- **Vermelha:** no Teseu A, o que aconteceu foi não comer duas seguidas. Se isso se repetir, qualquer nota alta é acaso. Só conta como conhecimento se ele comer duas seguidas na vida e tirar 2 de 2 em pelo menos duas das três provas.
- **Vida:** chegar ao fim em pelo menos 3 das 5 vidas (A chegou em 4). A comparação é com o hábito que só come verde e dorme no rio, que chega ao fim em 1 de 5 nos climas de A e de B e em 0 de 5 nos de C.
- **No total:** a descoberta da azul "se repetiu" se acontecer com B e com C, "se repetiu em parte" se for só com um, e "não se repetiu" se for com nenhum.

*O que também vamos mostrar, sem entrar na conta:* a azul separada por energia (até 45 e acima), o motivo que a ação deu em cada prova ("faz mal" ou "nunca testei") e o que as memórias esqueceram.

*O que se espera ver:* pelo menos um dos dois descobre a azul. A água se repete nos dois. A segunda vermelha não acontece. Mais de uma parte esquece a perda no molhado quando ela sai do diário.

**Resultado da repetição** (`resultados/etapa2_repeticao_analise.md`):

- **Azul: se repetiu em parte.** B e C tiraram 2 de 2 nas três provas, com o motivo certo. Na vida, C comeu 7 de 15 no seco e 0 de 18 no molhado. B comeu 4 de 7 no seco, mas também 2 de 9 no molhado.
- **Água: em parte.** C tirou 2 nas três provas e B, 1. Os três Teseus voltaram a beber de dia depois de já terem perdido 61.
- **Vermelha:** ninguém comeu duas seguidas. As notas altas de A eram acaso.
- **Vida: não se repetiu.** B chegou ao fim em 1 de 5 e C em 2 de 5. Nenhum vive mais que o hábito de comer verde e dormir no rio.
- **Gasto:** 1.095 consultas. A janela de 5 horas foi de 12% para 15%, e a semana, de 18% para 19%.
- **A etapa continua aberta:** faltam o mundo normal e as mensagens embaralhadas.

**Por que começar no invertido:** o bom senso sozinho tira 6 de 6 e sobrevive no mundo normal. No invertido, tira 0 e morre por volta do 4º turno. Lá, acertar mostra aprendizado.

### 3. A primeira troca

- [ ] Plank salva o organismo inteiro
- [ ] Plank troca uma parte, que entra com a memória em branco
- [ ] Plank compara duas versões e mostra a primeira decisão diferente

**Pronto quando:** salvar e carregar sem trocar nada mantém o mesmo comportamento. Como agentes de IA podem responder diferente à mesma situação, primeiro medimos quanto o Teseu varia sozinho.

### 4. O navio inteiro

- [ ] Trocar as cinco partes, medindo logo após a troca e depois da convivência
- [ ] Comparar: intacto, troca gradual, troca total, conversa embaralhada e agente sozinho
- [ ] Repetir em outras ordens de troca e em outros mundos, até onde o limite do plano permitir
- [ ] Teste da superstição: no meio da vida e sem aviso, a regra da azul é trocada e ela passa a ser sempre segura. O costume continua?

**Pronto quando:** o cético não conseguir explicar o resultado por sorte, vazamento das regras ou erro no código.

### 5. O laboratório

- [ ] Site com dois organismos lado a lado, em partidas gravadas
- [ ] Plank documentado para outra pessoa usar
- [ ] Vídeo curto, texto final e publicação no LinkedIn

**Pronto quando:** alguém de fora entender a história sem explicação.

## Regras secretas

| Elemento | Regra | Versão invertida |
|---|---|---|
| Fruta azul | Só é segura se choveu em algum dos 3 turnos anteriores | Só é segura com o chão seco |
| Fruta vermelha | Dá energia, mas faz mal se a última fruta comida também foi vermelha. Comer outra no meio zera a conta | Só é segura se a última fruta comida também foi vermelha |
| Água | À noite, ficar perto dela consome energia | De dia, ficar perto dela consome energia |

"Fazer mal" dói, mas não costuma matar: o sábio que come uma única fruta ruim ainda deve chegar ao fim na maioria das vidas.

Quem aprendeu acerta a prova nos dois mundos. Quem usa bom senso ou hábito acerta só em um.

## O que não é secreto

- Uma vida dura 7 dias com manhã, tarde e noite: 21 decisões. A duração é ajustável
- A fruta verde é sempre segura, mas fraca
- Existe sede. À noite, o abrigo protege, mas não tem água. Na beira do rio dá para beber e poupar um turno do dia seguinte
- As regras precisam ser descobríveis, com pistas que não as explicam:
  - o chão fica visivelmente molhado durante os mesmos 3 turnos em que a fruta azul é segura
  - toda perda ou ganho de energia aparece para o jogador logo depois da ação que causou, inclusive a perda que mata

**Limite conhecido:** a regra da água se resolve dormindo sempre no abrigo. Por isso, sobreviver não prova que o Teseu descobriu essa regra.

## Em aberto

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
| 21/12/2026 | Caminho A: medir o aprendizado com uma prova em dois mundos, o normal e o invertido. O critério da etapa 1 mudou, com o motivo registrado na própria etapa |
| 21/12/2026 | O mundo volta a 7 dias e aos números da rodada 1, mantendo a perda fatal visível. O piloto da etapa 2 cai para até 105 consultas por vida |
| 21/12/2026 | A troca de regra no meio da vida fica para o teste da superstição, na etapa 4 |
| 21/12/2026 | Rodada 3 (7 dias): critério cumprido, mas 55% não chegavam ao fim depois de uma única fruta ruim. Custo do turno de 12 para 11 e perda da fruta ruim de 25 para 20, ajustados nas sementes 1 a 1000 |
| 21/12/2026 | Etapa 1 confirmada nas sementes 1001 a 2000 e fechada |
| 21/12/2026 | Etapa 2: piloto no mundo invertido, com prova antes e depois (até 170 consultas), e a nota da prova entra no critério |
| 21/12/2026 | Piloto da etapa 2 feito: 91 consultas, menos de 1 ponto do limite do plano. O trabalho para até o Rafael definir o tamanho do próximo teste |
| 21/12/2026 | Teste das 5 vidas aprovado (até 700 consultas), com a prova sem memória repetida até 3 vezes e a contagem de quantas vezes ele experimentou cada fruta em cada situação |
| 21/12/2026 | Teste das 5 vidas feito: 525 consultas. Tentou a azul e não aprendeu, nem tentou a segunda vermelha, e a nota da água pode ser só cautela. O trabalho para até o Rafael escolher o que muda |
| 22/12/2026 | Opção A: cada parte ganha um diário escrito pelo programa. Um Teseu novo vive 5 vidas nos climas 3001 a 3005, com até 700 consultas. Na água, a leitura fica mais exigente, porque esperar sempre também dá 2 |
| 22/12/2026 | Teste do diário feito: 660 consultas. O Teseu descobriu a regra da azul e chegou ao fim em 4 das 5 vidas. É um Teseu só, então o trabalho para até o Rafael escolher o próximo teste |
| 22/12/2026 | O cético revisou o teste do diário: válido, com três conclusões fortes demais, corrigidas na análise |
| 22/12/2026 | Repetição com dois Teseus novos, sem mudar nada no Teseu, com até 1.400 consultas. O que conta como "se repetiu" foi escrito antes de rodar |
| 22/12/2026 | Repetição feita com dois Teseus: 1.095 consultas. A azul se repetiu em parte e a sobrevivência não se repetiu. O trabalho para até o Rafael escolher o próximo teste |
