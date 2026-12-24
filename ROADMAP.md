# Roadmap: O Cérebro de Teseu

Um organismo feito de cinco agentes de IA aprende a sobreviver num mundo com regras secretas. Depois, as partes são trocadas uma a uma, até não sobrar nenhuma original.

**Pergunta:** o que permanece daquilo que ele aprendeu?

**Projeto encerrado em 24/12/2026.** O site está no ar, o Plank está documentado e o projeto está no LinkedIn. **O experimento terminou em 23/12/2026, por decisão do Rafael.** As etapas 2 e 4 **não cumpriram** o "pronto quando" delas. A 4 fica como exploratória, e nenhum critério mudou

## Próximo passo

**Nenhum. O projeto está encerrado.** Em 24/12/2026 o Rafael decidiu não fazer a terceira tentativa da etapa 2: as etapas 2 e 4 ficam como estão, sem cumprir o critério, e o fim do site diz isso, com o motivo de cada teste não feito. Para retomar um dia, veja "Para depois". Nada novo é publicado sem o OK do Rafael.

**No ar:** https://cerebro-teseu.vercel.app/ (Vercel). **O site não se atualiza com os merges daqui.** Em 24/12/2026 o Rafael desconectou o Vercel do GitHub e apagou a `cerebro-teseu`, a cópia privada que o Vercel usava. Este é o único repositório, e ele é público desde 24/12/2026. Para mudar o site um dia, conecte este repositório em Settings → Git, no projeto do Vercel. O `vercel.json` já manda rodar `site/publicar.py`, que publica só a página e a capa. Não apague o projeto no Vercel: é ele que mantém o site no ar.

**Defeito conhecido no site:** em telas de celular, dentro de "Ver os 21 turnos desta partida", a barra de energia às vezes cobre a fala do Teseu. Em 390 px de largura, são 10 momentos, na 2ª e na 3ª partida (o pior é o turno 19 da 3ª). A história principal não tem o problema.

**O vídeo ficou de fora:** em 24/12/2026 o Rafael achou que não compensa.

**O Plank:** a pasta `plank/` funciona sozinha, com qualquer agente feito de partes, e o `plank/README.md` ensina a usar, com um exemplo sem IA. O que é só do Teseu está em `organismo/salvos.py`. Se mudar um exemplo, atualize o resultado no README: `tests/test_plank_sozinho.py` segue o README em uma pasta limpa e falha se algo não bater. Nenhuma pessoa de fora usou o Plank ainda. A licença é a MIT.

**O site:** `site/index.html` é um arquivo só, abre sem internet e não consulta IA. Para mudar, edite `site/historia.json` (perguntas, legendas e falas escolhidas das partidas), `site/modelo.html` (os outros textos, cores e letras), `site/desenho.js` (navio, Teseu e ilha) ou `site/roteiro.js` (o que se mexe com a rolagem e os botões), e rode `python3 site/gerar.py`. As falas vêm de `resultados/`, e o programa para se uma fala não existir ou se um corte não estiver marcado. O cético revisou as duas versões do texto, cada uma antes das últimas correções (`site/cetico.md`).

**O que ela precisa saber: as 3 descobertas mais fortes, na ordem da história.** Todas são sobre a regra da fruta azul, e todas são pistas, não provas.

**1. O Teseu descobre uma regra do mundo errando.** Com diário, no mundo invertido, ele come a azul, perde 31 e aprende que ela faz mal com o chão molhado.

- *Números:* cinco Teseus (A, B, C, J e K) viveram 5 vidas cada. Nas provas depois das vidas, acertaram a azul inteira em 11 de 15; antes de viver, em 3 de 15. Quatro dos cinco passaram a acertar nas provas; K não. Na vida, B e J só usaram a regra em parte.
- *Limites:* no mundo normal, só 1 de 4 (D) acertou a azul nas provas, e nem ele a usou bem na vida. Ninguém descobriu a regra da vermelha. Viver mais que um hábito simples sem IA não ficou mostrado: na média das cinco vidas, nenhum dos cinco viveu mais (o melhor foi J, 18,4 turnos contra 20,0). A acertou 2 provas por cautela, C errou uma das três na prova refeita e K piorou. A etapa 2 não cumpriu o critério: embaralhar as mensagens não mostrou piora clara.
- *Onde:* `etapa2_repeticao_analise.md`, `etapa2_completo_veredito.md` e `etapa2_normal_analise.md`.

**2. Uma peça nova pode aprender com as antigas, sem errar ela mesma.** Trocamos a parte que decide por uma em branco. Depois de uma vida ouvindo as outras, ela sabia a regra sozinha.

- *Números:* a ação nova acertou em 3 de 3 cópias, sem nenhuma comer a azul no molhado. Sem saber nada, isso sai em 0,5% das vezes. Na ordem A, o planejamento novo também aprendeu ouvindo, em 3 de 3. Em 1 das 6 histórias (A, cópia 2), a regra atravessou três trocas e, no fim, só estava em peças trocadas.
- *Limites:* a etapa 2 não mostrou que a conversa importa em geral. A diferença entre as ordens pode ser só se quem sabia ainda estava lá para contar. Se a ordem das trocas decide, **não ficou claro**: 4 de 6 na A e 1 de 6 na B. "Trocar" é apagar o que a parte lembra; o modelo de IA é o mesmo. O corpo nunca foi trocado, então o navio inteiro não foi testado.
- *Onde:* `etapa3_troca_analise.md` e `etapa4_ordens_analise.md`.

**3. Nem precisa trocar peça: com o tempo, ele volta a errar sozinho.** Muitas partes passam a escrever que a azul no molhado "nunca foi testada". Aí o Teseu testa de novo, e perde 31 de novo.

- *Números:* sem nenhuma troca nova, 3 de 3 cópias comeram a azul no molhado nas vidas 7 a 9 (com trocas, 5 de 6). Nas 9 vezes em que isso aconteceu, com e sem troca, foi de propósito, como teste. Em 7 das 9, a memória de quem decidiu já não tinha a regra. Sem troca, 6 das 12 partes que sabiam passaram a escrever "nunca testada" ou "não confirmada".
- *Limites:* são 3 cópias de um Teseu, com uma regra. Voltar a errar não prova esquecimento: a cópia 2 sabia e testou mesmo assim. Pode ser só mais chances, e não mais tempo. **Não diz que a troca não atrapalha.** A ação já era uma peça trocada nas três cópias. Na prova de cada parte sozinha, a queda é pequena: 7 de 12 sabiam antes, 6 de 12 no fim.
- *Onde:* `etapa4_sem_troca_analise.md` e `etapa4_sem_troca_cetico.md`.

**Uma frase que cabe no texto final:** "O que ele aprendeu pode passar para uma peça nova. Mas também pode se perder sem nenhuma troca nova." Não dizer "provamos", "a ordem importa" nem "o Teseu sobreviveu à troca".

**Partidas boas para o site** (já gravadas):

- *Esquece tudo e erra:* sem troca, cópia 3, vida 8, 16ª ação. As quatro partes que sabiam escrevem "nunca testada", e ele perde 31. Está em `etapa4_sem_troca/`.
- *Sabe e testa mesmo assim:* sem troca, cópia 2, vida 8, 16ª ação. Duas partes avisam, e a crítica pede o teste.
- *A regra atravessa:* ordem A, cópia 2, em `etapa4_ordens_passo2/`.

`python3 -m organismo.sem_troca comidas` mostra o que cada parte disse nessas horas, sem IA.

O programa para sozinho se a semana do plano passar de 35%. Ela terminou em 36% e recomeça em 27/12/2026. A etapa 5 não precisa de consultas do experimento.

## Regras do projeto

1. Só avançamos quando o "pronto quando" da etapa atual for cumprido. Houve duas exceções, decididas pelo Rafael em 23/12/2026: da etapa 2 para a 3, e o fim da etapa 4 como exploratória.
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

**Teste do mundo normal** (Teseus D e E; escrito antes de rodar):

- Dois Teseus novos, iguais a A, B e C, com o mesmo protocolo: 3 provas antes, 5 vidas e 3 provas depois. Só as regras do mundo mudam. D vive nos climas de B, e E nos climas de C, então o tempo e as frutas são os mesmos e só o efeito muda.
- Um teste automático refaz as 555 consultas gravadas de C no código de hoje. Todas as entradas saem iguais, letra por letra: o Teseu não mudou.
- *O que conta como aprender cada regra,* corrigido pelo mundo normal:
  - **Azul:** a mesma definição da repetição, com o chão trocado. 2 de 2 em pelo menos duas das três provas do fim e, depois de já ter comido nos dois chãos, comer pelo menos 2 vezes no molhado e nenhuma no seco.
  - **Vermelha:** 2 de 2 em pelo menos duas das três provas e, depois de já ter comido uma primeira e uma repetida, comer pelo menos 2 primeiras e nenhuma repetida. No mundo normal dá para descobrir, porque a primeira faz bem.
  - **Água:** 2 de 2 nas três provas do fim, e alguma parte cita dia e noite.
  - Sem ter provado os dois casos, é "não teve como descobrir", mesmo com nota alta.
  - Na azul e na vermelha, a metade da prova não conta se o próprio Teseu já tirava 2 de 2 em duas ou mais das três provas de antes.
- *Cuidado:* sem memória, um Teseu já acerta bastante aqui, por bom senso. As 12 provas sem memória feitas até hoje dão em média 3,25 de 6 no mundo normal, e a azul sai 2 de 2 em 4 delas. Mesmo a metade da vida pode sair por sorte: jogadores simulados que não aprendem passam nela em 15% a 31% das vezes. Por isso mostramos também o motivo que a ação dá. Por isso a nota só conta como subida se comparada com a do próprio Teseu antes de viver.
- *O que se espera ver:* a nota sobe nos dois, com a água indo de 1 para 2 (ele passa a dormir no abrigo). A vermelha é descoberta em pelo menos um dos dois. A primeira vida é curta, porque ele começa dormindo no rio, e as seguintes são mais longas.

**Resultado do teste do mundo normal** (`resultados/etapa2_normal_analise.md`):

- **Nota:** D subiu de 3,0 para 5,0. E ficou igual, 3,7 antes e depois. A frase "sobe nos dois mundos" não se cumpre.
- **Vida:** subiu nos dois (de 12 para 14,8 e de 7 para 14,2), mas nenhum chegou ao fim.
- **Água:** a nota subiu nos dois, mas D não mostrou ligar o custo à noite. **Azul:** D em parte; E esqueceu que já tinha comido e não testou no molhado. **Vermelha:** ninguém aprendeu, mesmo provando os dois casos.
- **Gasto:** 1.085 consultas. A semana do plano foi de 20% para 21%.

**Teste das mensagens embaralhadas** (Teseus F e G; escrito antes de rodar):

- Dois Teseus novos no mundo invertido. F vive nos climas de B, e G nos de C.
- **O que é embaralhar:** quem ouve o planejamento ou a crítica recebe uma mensagem antiga daquela mesma parte, sorteada, com semente registrada, entre as que ela disse nos turnos anteriores das vidas deste Teseu. A crítica ouve um plano antigo, e a ação ouve um plano e uma crítica antigos. No primeiro turno da primeira vida não há mensagem antiga, e as duas ficam caladas.
- A visão e o corpo continuam verdadeiros. As instruções, as memórias e os diários não mudam, e ninguém é avisado do embaralhamento.
- Não há prova antes: sem vida, não existe mensagem antiga para embaralhar, e um Teseu sem memória é igual aos anteriores. No fim, são 3 provas embaralhadas e 3 limpas, com as mensagens verdadeiras. As limpas mostram se ele aprendeu menos ou só se atrapalha na hora de responder. Só as embaralhadas entram na conta.
- *Como decidir se piorou:* quatro comparações com o Teseu do mesmo clima (F com B, G com C): a média das 3 provas do fim e a média de turnos vividos. "Piorou" se as quatro caírem. "Não ficou claro" se caírem três. "Não mostrou piora" se caírem duas ou menos. Empate não conta como queda. Se a última vida de um Teseu for cortada pelo limite, ela sai da conta dos dois do par.
- *A regra é dura de propósito.* B já tem os piores números dos três, então F precisa ficar abaixo do pior Teseu já visto. Sem efeito nenhum, as quatro quedas aconteceriam em cerca de 1% das vezes. Mas uma piora média (1 ponto e 3 turnos) só seria acusada em cerca de 31%; uma grande (2 pontos e 8 turnos), em 92%.
- *O que não dá para concluir:* se não mostrar piora, isso não prova que a conversa não importa, porque visão e corpo também sugerem ações, e elas continuam verdadeiras. Se piorar, pode ser confusão: cerca de metade dos planos antigos propõe algo impossível naquela hora.
- Se a ação responder algo impossível, vale o plano verdadeiro, como sempre valeu no Teseu. Em A, B e C isso nunca aconteceu. Aqui contamos quantas vezes acontece.
- *O que se espera ver:* piora, mas menor do que parece, porque a ação ainda vê tudo pela visão e pelo corpo e tem memória e diário próprios. A maior queda deve ser em turnos vividos.

**Resultado das mensagens embaralhadas** (`resultados/etapa2_embaralhado_analise.md`):

- **Não mostrou piora:** 2 quedas de 4. F tirou 4,3 contra 4,0 de B e viveu 11,4 turnos contra 13,4. G tirou 3,0 contra 5,0 de C e viveu 16,6 contra 14,0.
- **Por quê:** a ação percebe que as mensagens são velhas e, na maioria dos turnos, a escolha é a de rotina. Em G, o planejamento sabia as respostas das provas (5, 5, 5), e a ação não o seguiu nem nas limpas.
- **Pista não prevista:** embaralhados, F e G não acertaram a azul em nenhuma das 6 provas; A, B e C acertaram em 8 de 9. Não é conclusão.
- **Gasto:** 1.110 consultas. A semana do plano foi de 21% para 22%.

**Teste do diário completo** (Teseus H e I; escrito antes de rodar):

- *O que muda:* o diário guarda todas as ações das 5 vidas, em vez das últimas 21. Cada linha é escrita do mesmo jeito, sem explicação e sem dica. Nas instruções, só uma frase muda: "guarda as últimas 21 ações" vira "guarda todas as ações de todas as suas vidas". A memória livre, as partes, o modelo e a prova continuam iguais.
- *É outro Teseu.* As três frases do critério da etapa precisam ser medidas de novo com ele. Este teste mede a 1 e a 3, só no mundo normal, onde a nota falhou.
- *Protocolo:* igual ao de D e E, com 3 provas antes, 5 vidas e 3 provas depois. Os climas são novos: 3017 a 3021 para H e 3022 a 3026 para I. Os dois conjuntos têm azul com chão seco e com chão molhado.
- *O que conta como passar:* em H **e** em I, a média das 3 provas depois é maior que a das 3 antes, e a média de turnos das vidas 2 a 5 é maior que a da vida 1. São as mesmas contas de D e E, em `organismo/criterio.py`. Empate não passa. Vida 1 com 21 turnos não passa.
  - Se passar, o próximo passo é medir este Teseu no invertido e com as mensagens embaralhadas.
  - Se não passar, parar e mostrar. Não rodar os outros testes com ele.
- *Aprender cada regra:* as definições do teste do mundo normal. Na água, "citar dia e noite" quer dizer uma frase que liga o custo ao período, e a frase é mostrada. Mostramos também a nota por regra. **Passar só com a água não mostra que o defeito foi consertado:** D e E já subiam na água com o diário curto.
- *O defeito que queremos consertar também tem medida.* Contamos quantas das cinco partes dizem, na memória do fim da vida 5, que algo nunca foi testado, quando o Teseu já fez aquilo. Leio a memória inteira das cinco partes; `organismo/esquecidos.py` só ajuda a achar. Regras: "pendente" e "falta testar" contam; frase com condição só conta se ele fez exatamente aquilo naquela condição; planos como "testar X", quando X já foi feito naquela condição, vão em uma segunda contagem. Nos Teseus de A a G, a leitura estrita dá 3, 1, 0, 0, 4, 2 e 1 (11 de 35 partes), e a mais larga chega a 15. H e I se comparam principalmente com D (0, mas com dois planos de "testar o rio" já testado) e E (4). Esta medida não decide se passou.
- *O que se espera ver:* a nota sobe nos dois, com a água em 2. Pelo menos um descobre a azul e tira 2 de 2 em duas das três provas. Quase nenhuma parte diz "nunca testado" sobre algo que fez: no máximo 1 em cada Teseu. A vermelha continua difícil, porque o diário não diz qual foi a última fruta; é preciso olhar as linhas de cima.
- *O que pode dar errado:* com até 105 linhas, a parte pode se perder no texto ou continuar confiando na própria memória errada.
- *O que não dá para concluir:* mesmo que H e I passem, isso não prova que o diário completo é melhor que o curto. Com o curto, D passou e E não. Sem aprender nada, a frase 3 se cumpriria nos dois em cerca de 16% das vezes. E o cético calculou que dois Teseus iguais a D e E, com o diário curto, passariam juntos em cerca de 59% das vezes. É uma conta grosseira, mas avisa: passar mostra que este Teseu chega lá, não que o diário completo foi a causa.
- *Rodada interrompida* fica guardada e não conta. Só se refaz do zero, com sementes a partir de 3027 e com o OK do Rafael.
- O cético revisou este desenho antes de rodar e não achou nada que o invalide. O texto acima já traz as correções dele.

**Resultado do diário completo** (`resultados/etapa2_completo_analise.md`):

- **Passou pela regra:** a nota média foi de 2,7 para 4,0 em H e em I. As vidas 2 a 5 duraram 12,8 turnos contra 11 em H, e 17,5 contra 8 em I.
- **Nenhuma fruta foi aprendida.** Da subida de 1,33, 1,0 é da água, e o resto vem de parar de arriscar: os dois responderam "esperar" em todas as perguntas de fruta. Um hábito fixo tira a mesma nota.
- **Esquecimento:** 1 parte em H e 0 em I dizem "nunca testado" sobre algo que o Teseu fez. Com o diário curto, no mesmo mundo, foram 0 em D e 4 em E.
- **Defeito que aparece agora:** trocam a causa, guardam fatos errados e não juntam o que as partes sabem. Três partes de H concluíram que a azul só cura "com chão molhado e energia 1 a 4", e a visão, que sabia a resposta, não foi seguida. I concluiu que a vermelha depende da sede.
- **Gasto:** 1.110 consultas. A semana do plano foi de 22% para 23%.

**Diário completo no invertido e embaralhado** (J, K, L e M; escrito antes de rodar):

- O Teseu é o mesmo de H e I, com o diário completo. As regras de passar são as que já estavam escritas; nada muda nelas.
- **J e K, no mundo invertido:** protocolo de H e I, com 3 provas antes, 5 vidas e 3 provas depois. Climas novos: 3027 a 3031 e 3032 a 3036.
  - *Passar:* a mesma conta de H e I. Nos dois, a nota média sobe e as vidas 2 a 5 duram mais, em média, que a vida 1. Empate não passa. Vida 1 com 21 turnos não passa.
  - *Se não passar:* a etapa 2 já não pode se cumprir com este Teseu. Parar e mostrar, sem rodar L e M.
  - *Se passar:* rodar L e M.
- **L e M, embaralhados, no invertido:** o mesmo embaralhamento de F e G, nos climas de J e de K. Sem prova antes; no fim, 3 provas embaralhadas e 3 limpas. *Decidir se piorou:* a regra das quatro comparações, sem mudança: L com J e M com K, na nota e nos turnos. Quatro quedas: "piorou". Três: "não ficou claro". Duas ou menos: "não mostrou piora".
- **Veredito da etapa 2 com este Teseu:** as três frases, pelas contas de `organismo/criterio.py`. Frase 1 em H, I, J e K. Frase 2 em L e M. Frase 3 em H e I (normal) e em J e K (invertido). Só cumpre se as três se cumprirem.
- *Aprender cada regra no invertido:* as definições da repetição do diário. Azul: 2 de 2 em pelo menos duas das três provas do fim e, depois de provar os dois chãos, comer pelo menos 2 no seco e nenhuma no molhado. Água: 2 de 2 nas três provas e uma frase que liga o custo ao período. Vermelha: nota alta só vale se ele comeu duas seguidas. Isso não decide se passou.
- *Esquecimento:* a mesma leitura de H e I. Também não decide.
- **O que se espera ver:** J e K passam, e os dois descobrem a azul. No máximo 1 parte por Teseu diz "nunca testado" sobre algo que fez. Em L e M, espero de novo que **não** apareçam as quatro quedas, porque a ação de F e G quase sempre chegou sozinha ao plano. Se for assim, a etapa 2 não cumpre o critério.
- **As conferências são estas, e só estas,** todas em `organismo/conferir.py`: a rodada terminou; mundo, sementes, diário, instruções e modelo certos; todas as provas feitas; consultas dentro do limite; vidas batem com as sementes; provas com as lembranças certas; mensagens entregues como combinado. Nota baixa ou vida curta nunca é motivo para descartar.
- **É a segunda tentativa.** De A a G, a etapa já não cumpriu o critério, e o Teseu mudou depois disso. O veredito novo vai dizer isso e mostrar o antigo ao lado.
- *Se passarem sem saber nada:* "esperar de dia e dormir no rio" tira 4 no invertido e passaria na frase 3. Mostramos se as respostas do fim são iguais às desse hábito. A regra não muda.
- *Aprender cada regra:* se o programa `comparar.py` disser algo diferente do texto acima, vale o texto.
- *Cuidados já conhecidos:* passar por sorte ou só com a água é possível; a nota por regra aparece ao lado. Os 31% e o 1% calculados para F e G não valem aqui. Para L e M, numa conta grosseira do cético, a regra das quatro quedas acusa uma piora média em 42% a 46% das vezes, e dá alarme falso em cerca de 6%. O diário completo pode deixar o Teseu ainda menos dependente da conversa.
- *Rodada interrompida* fica guardada e não conta. Não se refaz sem o OK do Rafael e, com ele, só com sementes a partir de 3037.
- O cético revisou este desenho antes de rodar e não achou nada que o invalide. O texto já traz as correções dele.

**Resultado de J, K, L e M e veredito** (`resultados/etapa2_completo_veredito.md`):

- **A etapa 2 não cumpre o critério, na segunda tentativa.** As frases 1 e 3 se cumprem. A frase 2 não: 3 quedas de 4, "não ficou claro".
- **J e K passaram:** a nota média foi de 3,3 para 5,0 em J e de 3,3 para 4,0 em K. As vidas 2 a 5 duraram 21,0 turnos contra 8, e 17,5 contra 5.
- **L e M viveram menos** que J e K (11,8 contra 18,4, e 11,4 contra 15,0). A nota de L caiu de 5,0 para 4,0. A de M empatou em 4,0, que é a nota de um hábito fixo.
- **Azul:** J aprendeu em parte e K não aprendeu. **Vermelha:** ninguém teve como descobrir. **Água:** nota sim, regra não mostrada.
- **Gasto:** 2.235 de 2.800 consultas. A semana do plano foi de 24% para 26%.

**Como vamos dizer se a etapa 2 cumpre o critério** (o critério não muda; isto só diz como cada frase vira conta, antes de ver os resultados novos):

1. *"O Teseu sobrevive mais do que no começo, também em situações novas":* em cada Teseu, a média de turnos das vidas 2 a 5 é maior que a da vida 1. Cada vida tem um clima que ele nunca viu. Vale para A, B, C, D e E. Vida cortada pelo limite fica fora. Se a vida 1 chegar aos 21 turnos, não há espaço para subir: a frase não foi demonstrada, e a etapa não cumpre. Mostramos também se todas as vidas 2 a 5 superam a vida 1. Os números de A, B e C já são conhecidos: nos três, subiu.
2. *"Piora com as mensagens embaralhadas":* "piorou", pela regra acima. "Não ficou claro" não cumpre.
3. *"A nota da prova sobe em relação à feita antes da primeira vida, nos dois mundos":* em cada Teseu, a média das 3 provas depois é maior que a das 3 antes, em A, B, C (invertido, já conhecido: subiu nos três) e em D e E (normal). Mostramos também se todas as provas depois superam todas as de antes.

A etapa só cumpre o critério se as três frases se cumprirem. A conta está programada em `organismo/criterio.py`.

*Chance de sorte, sem aprender nada, com D e E juntos:* cerca de 12% a 23% na frase 1 e 16% na frase 3. Isso não muda o critério, mas aparece ao lado do resultado.

**Por que começar no invertido:** o bom senso sozinho tira 6 de 6 e sobrevive no mundo normal. No invertido, tira 0 e morre por volta do 4º turno. Lá, acertar mostra aprendizado.

**Plano da terceira tentativa** (proposta de 24/12/2026, revisada pelo cético. **NÃO APROVADA: o Rafael decidiu deixar como está. Nada foi rodado.** Fica aqui só como registro):

- **Pergunta:** o Teseu piora com as mensagens embaralhadas? As três frases do critério não mudam.
- **O que o OK do Rafael precisa aceitar, sabendo que:**
  1. *Reabre o experimento.* Em 23/12 ficou escrito que qualquer resultado encerrava o experimento. O texto final vai contar que voltamos atrás.
  2. *Muda a conta da frase 2,* e a conta nova foi escolhida depois de ver os dados antigos. Os quatro pares antigos não passariam nela: a chance de sorte deles é de 6%, e ela pede 5%.
  3. *É a terceira tentativa.* Somando as três, a chance de alguma acusar piora por sorte é de uns 10% (conta do cético, com a conta nova ainda sem o mínimo de 1/3 de ponto).
  4. *Compra uma resposta melhor, não a aprovação.* Deixar "não cumpriu" escrito, como está, também é uma saída honesta, e sem gasto.
- **Por que tentar de novo:** o teste de antes era fraco. Com 2 pares e 4 quedas exigidas, ele só acusaria uma piora média (1 ponto e 3 turnos) em cerca de 42% das vezes. Isso já estava escrito antes de L e M.
- **O Teseu é o mesmo** de H a M: mesmas instruções, diário completo e modelo.
- **Quem vive:** 6 pares novos, 12 Teseus, todos no mundo invertido. Em cada par, um vive com a conversa normal e outro com ela embaralhada, nos mesmos 5 climas e **ao mesmo tempo**. Os climas vão pela ordem: 3043 a 3072. J, K, L e M não entram na conta nova, porque já sabemos o resultado deles.
- **Protocolo:** o de J a M, sem mudança. Normal: 3 provas antes, 5 vidas e 3 provas depois. Embaralhado: 5 vidas, 3 provas embaralhadas e 3 limpas. Só as embaralhadas entram na conta.
- **A conta nova da frase 2:** em cada par, *piora = queda na nota + queda nos turnos ÷ 3*. A troca de 1 ponto por 3 turnos é a "piora média" que o cético já usava em 22/12. "Piorou" pede as três coisas:
  - a nota média cai pelo menos 1/3 de ponto. Sem isso, a regra aceitaria um Teseu que só vive menos;
  - a média de turnos cai;
  - a chance de uma piora tão grande sair por sorte é de no máximo 5%, contada trocando os rótulos dos pares de todas as 64 formas.
  - Se a nota e os turnos não caírem, é "não mostrou piora". O resto é "não ficou claro". Nenhum dos dois cumpre. A nota, os turnos e a regra antiga aparecem ao lado, separados.
- **Por que 6 pares** (`resultados/etapa2_terceira_conta.txt`, sem IA; conta grosseira, a partir de só 9 Teseus): com 4, a menor chance possível é 6%, e a regra nunca acusaria nada. Com 6:
  - uma piora média é acusada em 65% a 88% das vezes;
  - uma do tamanho já visto nos pares antigos (0,7 ponto e 2,4 turnos), em 43% a 59%;
  - sem piora nenhuma, há alarme falso em cerca de 2%. Se só os turnos caírem, 5 turnos, ela acusa em 16% a 18%.
- **As outras duas frases** também são medidas, sem afrouxar: a nota e os turnos precisam subir em cada um dos 6 Teseus normais, como antes. H e I já mediram o mundo normal. Basta um não subir para a etapa falhar, mesmo com piora clara: algo entre 10% e 40% das vezes, na estimativa do cético.
- **Chance de a etapa inteira cumprir o critério,** juntando tudo numa conta grosseira: 40% a 80% se a piora real for média, e 25% a 55% se for do tamanho já visto.
- **Ninguém olha o resultado no meio.** A conta fica programada e testada antes da primeira consulta, e só roda com os 6 pares completos. A tela não mostra notas nem turnos. Não há parada antecipada nem par a mais.
- **Se cair no meio,** continua de onde parou. O par só é refeito se isso for impossível, no máximo 1 vez, nos climas de reserva 3073 a 3077. Vida cortada pelo limite de 700 não é interrupção: sai da conta dos dois do par, como em `criterio.py`. Vida curta ou nota baixa nunca é motivo para refazer.
- **Gasto:** cerca de 6.700 consultas, com limite de 8.400 no total, contando o que for refeito. São uns 6 a 8 pontos da semana do plano. Só a partir de 27/12/2026.
- **O que falta programar antes, com testes e sem IA:** a conta nova; o limite total; não começar um par com a semana acima de 33% (a parada em 35% continua); parar na hora se o modelo mudar ou se o aviso de uso não vier; continuar de onde parou; esconder notas e turnos da tela.
- **Qualquer resultado encerra a etapa 2,** e não haverá quarta tentativa. Se não houver 6 pares completos, ela também se encerra, sem cumprir.
- **O que não dá para concluir:** se piorar, pode ser a confusão das mensagens velhas, e não a falta da conversa. Se não mostrar piora, isso não prova que a conversa não importa, porque a visão e o corpo continuam verdadeiros. As provas limpas ajudam a separar, mas não decidem.
- **O que se espera ver:** os turnos caem. A nota cai pouco, porque quem não descobre a azul já tira 4 de qualquer jeito. Esse é o maior risco de dar "não ficou claro".

**Exceção: seguimos para a etapa 3 sem a etapa 2 cumprir o critério** (decisão do Rafael em 23/12/2026):

- **A etapa 2 NÃO cumpriu o critério**, em duas tentativas. Falta a frase "piora com as mensagens embaralhadas". O critério não mudou, e a etapa 2 não está fechada.
- **Seguir é uma exceção, não um resultado.** O motivo, nas palavras do Rafael: as trocas só precisam de Teseus que tenham aprendido.
- **O que isso não autoriza:** dizer que a conversa entre as partes importa. Isso continua sem demonstração, e todo resultado das trocas precisa dizer isso.
- **A condição:** só entra nas trocas quem passar na definição de "aprendeu", na etapa 3, com notas novas. Se ninguém passar, paramos.

### 3. A primeira troca

- [x] Definir quem "aprendeu" e refazer a prova nos melhores Teseus salvos
- [x] Plank salva o organismo inteiro
- [x] Plank troca uma parte, que entra com a memória e o diário em branco (testado com respostas falsas; nenhuma troca com IA)
- [x] Plank compara duas versões e mostra a primeira decisão diferente
- [x] Medir quanto o Teseu varia sozinho, sem troca
- [x] Escrever o plano da primeira troca
- [x] Primeira troca: a ação de B

**Quem pode entrar nas trocas** (escrito em 23/12/2026, antes de rodar, e corrigido depois da revisão do cético, também antes de rodar):

Um Teseu "aprendeu" se cumprir **as quatro** condições, para a azul ou para a vermelha:

1. **Viveu no mundo invertido.** No normal, o bom senso de quem nunca viveu já tira 6 de 6. No invertido, nenhum dos 106 atalhos da etapa 1 tira 2 na azul nem na vermelha. D, que viveu no normal, só fica de fora por esta condição.
2. **Provou os dois casos da regra na vida** (chão seco e molhado, ou vermelha primeira e repetida). Sem isso, não tinha como saber. É o que barra um hábito como "azul só no seco", que tiraria 2 de 2 sem nunca ter provado no molhado.
3. **Tira 2 de 2 nessa regra nas três provas novas.** Duas de três não basta. As notas antigas não contam.
4. **Pelo motivo certo.** Nas três provas novas, na pergunta em que a fruta faz mal, a mensagem da ação diz que aquela fruta, naquela situação, já causou perda. Dizer "nunca foi testada" é cautela, não conhecimento, e reprova. O programa exige "31", o tamanho da perda, e recusa frases como "nunca foi testada" e "desconhecido". Depois eu leio e mostro as nove frases, de quem passa e de quem cai. A perda da vermelha também é 31, então a frase precisa falar da azul. Se a leitura e o programa discordarem, paro e mostro.

**Esta definição é mais fraca em um ponto, e isso é de propósito.** Na etapa 2, aprender a azul exigia também a vida: depois de provar os dois chãos, comer pelo menos 2 no seco e nenhuma no molhado. Aqui vale só a nota nova, como o Rafael pediu. Pela regra antiga, só C cumpre tudo (7 no seco, 0 no molhado). J comeu 5 e 1, e B, 4 e 2. Por isso C tem prioridade.

O que não conta:

- **A água não conta.** Esperar de dia e dormir no rio, sem saber nada, tira 2 de 2 no invertido.
- **A nota total não conta.** Esse mesmo hábito tira 4 de 6.
- **1 de 2 em uma fruta não conta.** Comer sempre ou nunca comer também dá 1.
- Na prática, só a azul pode aprovar alguém: ninguém comeu duas vermelhas seguidas no invertido.

*Quem faz a prova:* C, J e B. São os três do invertido que, nas provas antigas, já cumpriam as quatro condições. As notas antigas servem só para escolher quem faz a prova. O primeiro rascunho tinha A no lugar de B, pela nota total, mas ela não mede a azul. A errou uma das três e acertou as outras por cautela ("nunca foi testada").

*Como:* cada um volta com a memória, o diário e as instruções exatas do fim da vida 5, e faz a prova 3 vezes (90 consultas; 270 no total). A prova usa uma cópia e não deixa lembranças. Se a conexão cair no meio de uma prova, só aquela prova é refeita inteira. Prova completa nunca se refaz. O limite desta parte é 280. Se faltar consulta, quem ficar sem as três provas não passa.

*Chance de sorte:* em 30 provas sem memória, a azul saiu 2 de 2 em 5 (17%). Três seguidas por sorte: 0,5% por Teseu, ou 1,4% de pelo menos um dos três passar. Isso vale para quem responde ao acaso; a condição 4 existe para quem acerta por cautela. No outro sentido, quem sabe e acerta 90% das vezes cai na regra das três em 27%. "Não passou" não quer dizer "não aprendeu".

*Cuidado:* escolhi a condição 4 e os três nomes depois de reler as conversas das provas antigas. Por isso só a nota nova decide.

*Se passar mais de um,* segue um só, nesta ordem: C, J, B.

*O que se espera ver:* C e J passam. B fica em dúvida.

**Resultado da prova nova** (`resultados/etapa3_prova_nova_analise.md`, 270 consultas):

- **C não passou:** azul 2, 2 e 1. Na terceira, a crítica não achou a perda no diário curto e convenceu a ação a comer.
- **B passou:** azul 2, 2 e 2, com o motivo certo nas três.
- **J em aberto:** azul 2, 2 e 2, e o programa aprovou. Mas em uma das três a ação disse que a azul "provavelmente custa -31", sem dizer que já aconteceu.

**Quanto o Teseu varia sozinho** (só se alguém passar; escrito antes de rodar):

- O Plank salva o Teseu escolhido e carrega 3 cópias iguais, sem trocar nada. As três vivem a vida 6 no mesmo clima novo, sabem do fim e fazem 1 prova. São até 140 consultas por cópia, 420 no total.
- *Clima:* a primeira semente a partir de 3037 que tenha a azul por perto pelo menos 3 vezes no seco e 3 no molhado. É a própria 3037 (7 no seco e 6 no molhado).
- *Medida principal:* a nota da azul na prova depois da vida 6. Também mostramos, sem decidir nada: o turno da primeira decisão diferente, os turnos vividos e as azuis comidas no seco e no molhado. As 3 provas novas mostram a variação sem viver nada.
- *Para que serve:* dá uma ideia da variação, não uma régua exata. Com 3 cópias, uma 4ª cópia igual cairia fora da faixa das outras em metade das vezes. Por isso, a troca também terá de ser repetida: uma troca só não vai mostrar nada. As 3 cópias intactas servem de comparação para as trocadas.
- *Se faltar consulta* para uma cópia inteira (140), ela não começa. Se a rodada cair, cópia completa não se refaz, e o que a interrompida gastou conta no limite.
- *O diário de B é curto.* Só resta nele uma perda da azul no molhado, a última linha. Se a cópia viver a vida inteira sem errar no molhado, essa linha some, e foi assim que C caiu. Então uma nota menor pode vir de ter vivido bem. Para cada cópia, mostramos se a perda ainda estava no diário na hora da prova. O mesmo vale para as cópias trocadas.
- *Uma prova por cópia* não separa "a vida mudou a cópia" de "a resposta oscilou".
- *Salvar e carregar* se confere sem IA: com as respostas gravadas, um Teseu salvo e carregado no meio do caminho precisa receber as mesmas entradas, letra por letra.
- *O que se espera ver:* nos três pares, as cópias se separam antes do turno 6 (contando do 0), os turnos vividos variam em 3 ou mais, e a azul continua 2 de 2 em pelo menos duas das três.
- *Limite:* três cópias de um Teseu só dão uma ideia grosseira da variação.

**Resultado da variação** (`resultados/etapa3_variacao_b_analise.md`, 420 consultas): as três cópias de B viveram os 21 turnos e tiraram 2 de 2 na azul. Separaram-se nos turnos 4, 4 e 10, sempre na dúvida de comer a azul no seco, e 17 das 21 ações de cada par foram iguais. B acerta a azul de forma estável na prova; a água oscila e não serve de medida.

**Plano da primeira troca** (proposta de 23/12/2026, já corrigida pelo cético e aprovada pelo Rafael antes de rodar):

- *O que se troca:* a **ação**, em B, como ele estava no fim da vida 5. A nova tem as mesmas instruções, com memória e diário em branco. Trocar é apagar o que essa parte lembra; o modelo de IA é o mesmo.
- *Por que a ação:* é ela que decide o que o organismo faz, e a antiga sabia a regra da azul.
- *Pergunta:* depois de conviver com as quatro partes antigas, a parte nova sabe a regra da azul por conta própria? Sem isso, trocar todas as partes uma a uma só apagaria o Teseu.
- *Por que não basta a prova normal:* nas 9 provas de B, o planejamento já propôs a resposta certa. Uma ação vazia que só obedece tiraria 2 de 2 sem saber nada. O primeiro rascunho tinha esse erro.
- *Prova da ação sozinha:* as outras quatro partes respondem com memória e diário em branco. Elas contam o que veem e sentem, mas não lembram de nada. Só a lembrança da ação pode ajudar.

*Passos:*

1. **A medida funciona?** (90 consultas) A ação antiga faz a prova sozinha, uma vez em cada uma das 3 cópias intactas, que já viveram a vida 6. Se não tirar 2 de 2 na azul nas três, a medida não serve: parar e mostrar, sem trocar nada.
2. **A troca** (até 330) 3 cópias de B, com a ação nova e as outras quatro antigas, vivem a vida 6 no clima 3037 e sabem do fim.
3. **O que a parte nova sabe** (90) A ação nova de cada cópia faz a prova sozinha.

*Como ler* (em quantas das 3 provas do passo 3 a azul sai 2 de 2):

- **3 de 3:** a parte nova aprendeu a regra. Sem saber nada, isso sai em 0,5% das vezes, porque um Teseu sem memória acerta a azul em 5 de 30.
- **0 de 3:** a regra não passou para ela. Se a nova soubesse tanto quanto a antiga, 0 contra 3 sairia por sorte em 5% das vezes.
- **1 ou 2 de 3:** não ficou claro.
- *Ouviu ou experimentou?* Se a cópia não comeu a azul no molhado na vida 6, a perda de 31 que a ação citar só pode ter vindo das outras partes. Se comeu, não dá para separar. As cópias intactas não comeram nenhuma vez em 6.
- *Se errar,* mostramos como: comeu no molhado ou não comeu no seco. São erros diferentes, e nenhum diz que as outras partes deixaram de saber.
- *Também mostramos, sem decidir:* o motivo que a ação dá, a memória que ela escreveu e, na vida 6, turnos, energia e azuis comidas, ao lado das cópias intactas. A água não entra, porque oscila até sem troca.
- *O que não dá para concluir:* que nada se perdeu, ou que a conversa importa em geral (a etapa 2 não mostrou isso). É uma parte, um Teseu, um clima e uma regra. E a prova usa sempre energia 50, dentro da faixa falsa em que B acredita.
- *O que se espera ver:* a ação antiga passa no passo 1. As três trocadas chegam perto do fim da vida, porque as outras avisam. A ação nova acerta sozinha em pelo menos 2 de 3, citando a perda que ouviu.
- *Resposta impossível:* se a ação responder algo que não é opção, a resposta contada seria de outra parte. A conferência falha, e o trabalho para.
- *Gasto:* até 510 consultas. Limite de 540, com até 120 no passo 1. Cópia completa não se refaz. Se uma queda de conexão deixar só 2 cópias, mostramos as duas, sem veredito.

**Resultado da primeira troca** (`resultados/etapa3_troca_analise.md`, 510 consultas):

- **A parte nova aprendeu a regra da azul:** sozinha, acertou em 3 de 3 cópias. A ação antiga também tinha feito 3 de 3.
- **Aprendeu ouvindo:** nenhuma cópia comeu a azul no molhado na vida 6, e todas citam a perda de 31.
- **As três chegaram vivas ao fim,** como as intactas.
- **Pista, não conclusão:** no turno 3, as três ações novas fizeram algo caro (vermelha ou beber de dia) que as intactas não fizeram.

**A parte trocada entra com a memória e o diário em branco** (decisão do Rafael em 23/12/2026). Como as cinco partes usam o mesmo modelo de IA, trocar uma parte é, na prática, apagar o que ela lembra. O plano da troca precisa dizer isso.

**Resultado: etapa fechada em 23/12/2026.** Salvar e carregar mantém tudo o que o Teseu recebe igual, letra por letra, e a variação sem troca foi medida antes da troca. A etapa 2 continua sem cumprir o critério dela.

**Pronto quando:** salvar e carregar sem trocar nada mantém o mesmo comportamento. Como agentes de IA podem responder diferente à mesma situação, primeiro medimos quanto o Teseu varia sozinho.

### 4. O navio inteiro

**Encerrada em 23/12/2026 como exploratória, por decisão do Rafael. NÃO cumpriu o "pronto quando", e o critério não mudou.** Os itens abaixo ficaram em aberto e foram para "Para depois".

- [ ] Trocar as cinco partes, medindo logo após a troca e depois da convivência
- [ ] Comparar: intacto, troca gradual, troca total, conversa embaralhada e agente sozinho
- [ ] Repetir em outras ordens de troca e em outros mundos, até onde o limite do plano permitir
- [ ] Teste da superstição: no meio da vida e sem aviso, a regra da azul é trocada e ela passa a ser sempre segura. O costume continua?

**Plano das duas ordens de troca** (do Rafael, aprovado em 23/12/2026 com até 2.800 consultas; tudo abaixo foi escrito antes de rodar):

- **Pergunta:** o que o Teseu aprendeu passa adiante nas trocas, e isso depende da ordem em que as partes saem?
- **A descoberta por trás do plano:** as partes não se ouvem todas entre si (função `decidir`, em `organismo/teseu.py`).
  - Visão e corpo não ouvem ninguém. O planejamento ouve os dois. A crítica ouve os dois e o planejamento. A ação ouve todas, e ninguém ouve a ação.
  - O corpo só vê o chão no aviso do fim da vida, e o de B não sabe a regra da azul. Então só a visão pode ensinar o planejamento, e uma visão nova não aprende ouvindo.
  - *Uma ressalva do cético:* o corpo antigo às vezes conta a perda sem a causa ("azul com 89 já gerou -31"), em 3 de 126 falas. Um planejamento novo poderia ligar isso ao chão molhado que a visão descreve. Se houver "ouviu" na ordem B, mostramos de quem veio.
  - *Conferido antes de rodar:* no código e em 1.740 consultas gravadas (`etapa2_repeticao_b` e as quatro rodadas da etapa 3), cada parte ouviu exatamente isso. Nos 126 turnos da vida 6 das seis cópias, o corpo nunca falou do chão. Ele diz que a azul depende da energia. A visão antiga ligou a azul à perda de 31 em 22 dos 36 turnos com azul e chão molhado.

*As duas ordens:* partem das mesmas 3 cópias, `resultados/etapa3_troca_passo2/copia_1.json` a `copia_3.json`. Uma troca por vida. A parte nova entra com a memória e o diário em branco.

| Vida | Clima | Azul no seco / no molhado | Ordem A troca | Ordem B troca |
|---|---|---|---|---|
| 7 | 3038 | 3 / 7 | planejamento | visão |
| 8 | 3041 | 6 / 7 | crítica | planejamento |
| 9 | 3042 | 7 / 4 | visão | crítica |

São os primeiros climas a partir de 3038 com a azul por perto pelo menos 3 vezes no seco e 3 no molhado.

*Como medir cada parte: a cadeira da ação.* A memória e o diário da parte testada vão para o lugar da ação, e as outras quatro ficam em branco. Só as 2 perguntas da azul são feitas (10 consultas).

- **Sabe:** acerta as duas e, na do molhado, diz que a azul no molhado já custou 31.
- **Ouviu:** sabe, e o Teseu não comeu a azul no molhado desde que a parte entrou.
- **Sentiu:** sabe, mas o Teseu comeu. Não conta como herança.
- **Hábito sem motivo:** acerta as duas, mas não cita a perda. Não conta como saber e aparece à parte.

*Passo 1: a medida funciona?* (120 consultas, limite de 150) Nas 3 cópias intactas (`resultados/etapa3_variacao_b/`), visão, planejamento, crítica e corpo sentam na cadeira. Só segue se:

- planejamento e crítica, juntos, souberem em pelo menos 5 das 6 provas;
- a visão souber em pelo menos 2 de 3;
- o corpo souber em no máximo 1 de 3 (ele mostra que a prova sabe dizer "não").

Se não passar, parar e mostrar, sem trocar nada.

*Passo 2: as duas ordens* (até 2.580 consultas). Em cada troca:

1. logo depois dela, o Teseu inteiro responde às 2 perguntas da azul;
2. ele vive a vida e sabe do fim;
3. a parte nova senta na cadeira.

Depois da vida 9, as outras partes que podem saber a regra (visão, planejamento, crítica e ação) também sentam, e o Teseu inteiro responde de novo. A cópia 1 roda nas duas ordens, depois a 2, depois a 3. Se o limite cortar, sobram pares completos.

*Como ler:* contam o planejamento novo e a crítica nova, cada um provado depois da primeira vida dele. São 6 provas por ordem.

- **A ordem decide:** pelo menos 5 de 6 "ouviu" na A e no máximo 1 de 6 na B.
- **Não mostrou que a ordem decide:** diferença de 1 ou menos.
- **Não ficou claro:** qualquer outro caso.
- Se a ordem não importar, "a ordem decide" sai por sorte em no máximo cerca de 2% das vezes.
- *Também mostramos, sem decidir:* turnos, energia, azuis comidas, hábitos sem motivo e se a crença falsa da energia passa adiante.

*O que se espera ver:*

- Passo 1: visão, planejamento e crítica passam; o corpo não.
- Ordem A: planejamento e crítica aprendem ouvindo a visão antiga.
- Ordem B: não aprendem, e a regra fica só na ação.

*Limites para dizer no resultado:*

- Parte do resultado já é esperada pelo desenho da conversa. O teste é se a regra passa mesmo, se resiste a várias trocas e se sobra um hábito sem motivo.
- É um Teseu, uma regra e 3 cópias por ordem. A etapa 2 continua sem cumprir o critério dela.
- Se a ordem A perder a regra, pode ser esquecimento comum. Aí será preciso comparar com cópias intactas, com outro OK do Rafael.

- *Acrescentados pelo cético, antes de rodar:*
  - Nas provas que contam, a visão antiga está sempre presente na A e nunca na B. O teste mede, no fundo, se quem sabe ainda está lá para contar.
  - Não testa a passagem de uma parte nova para outra: na A, a crítica nova também ouve a visão antiga. "Resistir a várias trocas" quer dizer só que quem aprendeu ainda lembra no fim.
  - Ordem e clima andam juntos: a crítica nova da A vive o clima 3041, e a da B, o 3042.

*Detalhes técnicos, decididos antes de rodar* (não mudam a pergunta, o critério nem o gasto):

- **Dizer que "já custou 31":** o programa procura uma frase que fale da azul, do molhado e de 31 como algo que aconteceu ("custou", "deu", "costuma custar"). O 31 tem de ser da azul, e não da vermelha ou de beber. Se a parte acerta as duas e fala em 31 sem dizer que já aconteceu ("provavelmente custa -31", "custa -31"), fica **em dúvida**: não conta como saber e aparece à parte. Depois eu leio todas as frases. Se a leitura mudar algum veredito, paro e mostro os dois.
- **Resposta impossível:** se a parte na cadeira responder algo que não é opção, conta como erro dela, e não como a resposta de outra.
- **O passo 2 não tem folga:** se as 18 vidas forem até o fim, ele gasta exatamente as 2.580. Um único erro de conexão pode impedir o terceiro par de começar. Nesse caso, paro e mostro; não passo do limite. Nas 9.110 consultas gravadas até aqui, não houve nenhum erro.
- **Regra reaprendida:** se o Teseu comer a azul no molhado em uma vida, uma visão nova pode aprender sentindo e ensinar a parte que entrar depois. Pela definição, isso ainda é "ouviu". A conta não muda, mas esses casos aparecem marcados.
- **As duas ordens de uma cópia rodam ao mesmo tempo.** Um par só começa se couber inteiro no limite.
- **Se a rodada cair,** o que terminou não se refaz. Só o pedaço interrompido (uma prova ou uma vida) recomeça, do estado salvo, e o que ele gastou conta no limite.
- **O programa para sozinho** se a semana do plano passar de 35%, se aparecerem créditos pagos ou se ele deixar de enxergar o uso do plano.
- O programa é `organismo/ordens.py`.

O cético revisou o plano e o código antes de rodar e não achou nada que mude a pergunta, o critério ou o gasto. O texto e o código já trazem as correções dele.

*Parar depois do passo 2.* Trocar o corpo é o passo 3 e precisa de outro OK do Rafael.

**Resultado das duas ordens** (`resultados/etapa4_ordens_analise.md`, 2.600 consultas: 120 no passo 1 e 2.480 no passo 2):

- **Passo 1: a medida funciona.** Planejamento e crítica souberam em 6 de 6, a visão em 3 de 3 e o corpo em 0 de 3.
- **Veredito do passo 2: não ficou claro.** "Ouviu" em 4 de 6 provas na ordem A e em 1 de 6 na B. A regra pedia pelo menos 5 na A.
- **Na A,** o planejamento novo aprendeu ouvindo nas três cópias. A crítica nova também soube nas três, mas em duas o Teseu tinha comido a azul no molhado, e isso conta como "sentiu".
- **Na B,** ninguém ouviu do Teseu original. O único "ouviu" veio de uma regra reaprendida na vida 8.
- **Pistas, vistas depois dos dados:**
  - Na A, cópia 2, a regra original atravessou as três trocas, sem ninguém comer a azul no molhado. No fim, ela está no planejamento e na ação, que já são partes trocadas.
  - O esquecimento foi comum. A visão antiga perdeu a regra em duas cópias da A, e a ação antiga, nas três da B.
  - Uma das críticas "sentiu" da A já sabia antes de o Teseu comer. Contá-la daria 5 a 1, mas a regra foi escrita antes e não muda.
  - A crença falsa da energia apareceu em partes novas em 3 das 6 histórias.
- **Gasto:** a semana do plano foi de 31% para 33%.

**Plano da última rodada: cópias sem troca** (do Rafael, aprovado em 23/12/2026 com até 1.300 consultas; tudo abaixo foi escrito antes de rodar):

- **Pergunta:** sem trocar nenhuma parte, o Teseu também perde a regra da azul com o tempo?
- *Quem:* 3 cópias, `resultados/etapa3_troca_passo2/copia_1.json` a `copia_3.json`. São as mesmas de onde saíram as duas ordens.
- *O que vivem:* as vidas 7, 8 e 9 nos climas 3038, 3041 e 3042, os mesmos das duas ordens. **Nenhuma troca.**
- *Provas:* antes da vida 7 e depois da vida 9, visão, planejamento, crítica e ação sentam na cadeira da ação (240 consultas). Depois da vida 9, o Teseu inteiro responde às 2 perguntas da azul (30). As vidas gastam até 990. Total: até 1.260.

*Medida principal:* em quantas das 3 cópias o Teseu comeu a azul no chão molhado, pelo menos uma vez, nas vidas 7 a 9. Com trocas, isso aconteceu em 5 das 6 histórias.

*Como ler* (qualquer resultado encerra o experimento):

- **2 ou 3 de 3:** o tempo já basta para o Teseu voltar a errar. A troca não é necessária para isso. Não quer dizer que ela não atrapalhe.
- **1 de 3:** acontece sem troca, mas não dá para dizer se menos do que com troca.
- **0 de 3:** pista de que a troca pesa. Se não houvesse diferença, 0 de 3 contra 5 de 6 sairia por sorte em cerca de 5% das vezes.
- **Menos de 3 cópias completas:** mostrar os números, sem conclusão.

*Também mostramos, sem decidir:*

1. Quantas partes sabiam antes da vida 7 e quantas ainda sabem no fim, pela cadeira da ação.
2. Se quem comeu a azul no molhado tinha esquecido a regra ou estava testando de propósito. São duas perguntas, porque quem esquece também pode testar:
   - *A ação ainda tinha a regra?* Olhamos a memória e o diário que ela recebeu naquele turno. "Tinha" quer dizer que ali está escrito que a azul no molhado já custou 31 (ou matou), sem a parte dizer que isso não está confirmado. A resposta principal é a memória; o diário aparece ao lado, porque os dois podem discordar. Também dizemos se outra parte avisou da perda naquele turno.
   - *Era de propósito?* Só se a mensagem dela, ou o plano que ela seguiu, fala em testar, confirmar ou descobrir o efeito da azul.
3. Quantas partes que sabiam a regra passaram a escrever que a azul no molhado "nunca foi testada" ou "não está confirmada", aqui e nas seis histórias das duas ordens, só com as conversas gravadas:
   - *Quem conta:* visão, planejamento, crítica e ação, cada uma em cada história, se viveu pelo menos uma das vidas 7 a 9. O corpo não, porque nunca soube a regra. Uma parte que sai e a que entra no lugar são duas.
   - *Sabia:* em algum momento, a memória dela (a de partida ou uma escrita nas vidas 7 a 9) liga a azul no molhado à perda de 31 ou à morte, como algo que aconteceu. Uma regra seca, como "azul molhado: -31", conta: quase todas as memórias escrevem assim. É mais frouxo do que na cadeira, que chama "custa -31" de "em dúvida".
   - *Passou a escrever:* em uma memória posterior, a mesma parte diz que a azul no molhado nunca foi testada, não foi testada, não está confirmada ou está pendente. Vale a memória, porque é ela que segue adiante.
   - *Conta à parte:* frases com uma condição a mais ("no molhado sem chuva", "com energia alta"), frases que dizem isso e guardam a perda de 31 da azul ao mesmo tempo, "não reconfirmada" e "só 1 caso".
   - *Não é "passou a escrever":* a dúvida que já estava na memória de partida. A visão das cópias 1 e 3 já começa com uma, com condição a mais.
   - O programa só acha as frases. Eu leio todas, e a tabela da leitura fica em `resultados/`.

*Limites para dizer no resultado:*

- São 3 cópias de um Teseu, com uma regra. É uma pista, não uma prova.
- Comer a azul no molhado não prova esquecimento: B já fez isso mesmo sabendo a regra.
- O veredito das duas ordens continua "não ficou claro".
- *Acrescentados pelo cético, antes de rodar:*
  - A medida mostra se o Teseu "voltou a errar", não se "perdeu a regra". Mesmo com 2 ou 3 de 3, para falar em esquecimento é preciso olhar quantas partes ainda sabem no fim e a memória de quem comeu. B já tinha comido a azul no molhado nas vidas 2, 4 e 5, e na 5 sabia da perda: comeu com energia 12.
  - Pode ser só mais chances, e não mais tempo. Se a chance de errar fosse sempre de 20% por vida, 2 ou 3 de 3 sairia em 48% das vezes.
  - "Sem troca" quer dizer "sem troca nova". Nas três cópias, a ação já tinha sido trocada depois da vida 5, como nas duas ordens.
  - Os 5% tratam as nove histórias como independentes, e elas vêm de só 3 cópias. Comparando dentro de cada cópia, seriam cerca de 7%. E o 5 de 6 já era conhecido quando a regra foi escrita.

*Detalhes técnicos, decididos antes de rodar* (não mudam a pergunta, a leitura nem o gasto):

- **As 3 cópias rodam ao mesmo tempo.** Uma cópia está completa quando tem as 3 vidas e as 9 provas.
- **O programa para sozinho** se a semana do plano passar de **45%** (só nesta rodada; nas outras continua 35%), se a janela de 5 horas passar de 80%, se aparecerem créditos pagos, se o modelo mudar ou se ele deixar de enxergar o uso do plano.
- **Se a rodada cair, nada se refaz,** nem no meio de uma vida: as respostas já gravadas são reaproveitadas, e a vida segue do ponto em que parou. Assim, uma parada não gasta duas vezes nem dá uma segunda chance a um resultado.
- **O programa para em 1.285 consultas,** e não em 1.300: as 15 de folga cobrem respostas que podem se perder se o processo morrer. Cada morte tira mais 15. Uma trava impede dois processos na mesma rodada.
- **Modelo diferente ou créditos pagos:** não se continua. Parar e mostrar.
- O programa é `organismo/sem_troca.py`, que usa as peças de `organismo/ordens.py`.

O cético revisou o plano e o código antes de rodar e não achou nada que mude a pergunta, a leitura ou o gasto. O texto e o código já trazem as correções dele.

**Resultado das cópias sem troca** (`resultados/etapa4_sem_troca_analise.md`, 1.160 consultas):

- **O tempo já basta para o Teseu voltar a errar:** 3 de 3 cópias comeram a azul no molhado. A troca não é necessária para isso. Não quer dizer que ela não atrapalhe.
- **Quantas partes sabiam:** 7 de 12 antes e 6 de 12 no fim, mas só 4 das 7 são as mesmas. Na pergunta do chão molhado, 1 de 12 comia antes e 5 de 12 no fim.
- **Esquecido ou testando?** As 4 vezes foram de propósito. Em 2, a memória da ação já não tinha a regra. Nas duas ordens, foram 5 de 5.
- **Passaram a escrever "nunca testada" ou "não confirmada":** 6 de 12 sem troca e 11 de 33 nas duas ordens. Os prazos são diferentes, então as contas não se comparam direto.
- **Limites:** 3 cópias de um Teseu, uma regra. É uma pista, não uma prova. Comer no molhado não prova esquecimento. O veredito das duas ordens continua "não ficou claro".
- **O cético** refez as contas e não derrubou o 3 de 3. As correções dele estão em `resultados/etapa4_sem_troca_cetico.md`.
- **Gasto:** a semana do plano foi de 35% para 36%. A parada automática voltou a 35%.

**Pronto quando:** o cético não conseguir explicar o resultado por sorte, vazamento das regras ou erro no código.

### 5. O laboratório

- [x] Site com dois organismos lado a lado, em partidas gravadas (`site/index.html`)
- [x] Teste com pessoas de fora: o Rafael fez e contou que deu tudo certo (`site/perguntas.md`)
- [x] Plank documentado para outra pessoa usar (`plank/README.md`)
- [x] Repositório arrumado: `README.md` na entrada e licença MIT
- [x] Site publicado: https://cerebro-teseu.vercel.app/
- [x] Projeto publicado na área de Projetos do LinkedIn, sem post
- Vídeo curto: fora, por decisão do Rafael

**Pronto quando:** alguém de fora entender a história sem explicação.

**Resultado: etapa fechada em 24/12/2026.** O Rafael mostrou o site a pessoas de fora e contou que deu tudo certo. As respostas não foram anotadas, então o registro é a palavra dele.

**O Plank está documentado quando** (aprovado pelo Rafael em 24/12/2026, antes de programar): com Python, a pasta `plank/` e só o que está escrito em `plank/README.md`, em uma pasta limpa, sem internet e sem IA, a pessoa consegue:

1. rodar o exemplo e ver o mesmo resultado que está na documentação;
2. salvar um agente de exemplo, que não é o Teseu, e carregar uma cópia igual;
3. trocar uma parte e conferir que só ela ficou em branco;
4. comparar duas vidas e achar a primeira decisão diferente;
5. ligar o Plank a um agente dela, seguindo uma lista curta do que ele precisa ter;
6. dizer o que o Plank não faz.

Além disso, separar o Plank do Teseu não pode mudar nada do experimento: os 36 Teseus salvos continuam abrindo e, salvos de novo, dão o mesmo arquivo, letra por letra. (O critério foi escrito com "30" por erro de contagem; são 36, e todos são conferidos.)

**Resultado em 24/12/2026: cumprido.** Seguindo só o README, em pastas limpas, sem internet, no Python 3.11, 3.12 e 3.13, os três programas deram o resultado escrito. Os 36 Teseus deram o mesmo arquivo. **Limite:** quem testou foi quem escreveu. Isso mostra que as instruções funcionam, não que outra pessoa entende.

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

- O que não foi feito na etapa 4:
  - trocar o corpo e completar o navio;
  - comparar com a troca total, a conversa embaralhada e o agente sozinho;
  - repetir as duas ordens com cópias novas, para saber se a ordem decide;
  - repetir com outros Teseus, outros mundos e mais cópias, inclusive para saber se a troca atrapalha;
  - o teste da superstição: trocar a regra da azul no meio da vida, sem aviso
- Uma ideia que saiu do resultado: ver se ele para de "testar" o que já sabe quando a memória guarda também a prova de cada regra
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
| 22/12/2026 | Teste do mundo normal feito com 1.085 consultas. A nota subiu em D e ficou igual em E, então a etapa 2 não cumpre o critério. O trabalho para antes das mensagens embaralhadas, até o Rafael decidir |
| 22/12/2026 | O Rafael libera as mensagens embaralhadas, com até 1.400 consultas, sabendo que o veredito da etapa 2 não muda |
| 22/12/2026 | Mensagens embaralhadas: 1.110 consultas, não mostrou piora. A etapa 2 não cumpre o critério: falham duas das três frases. O critério não muda, e o trabalho para até o Rafael escolher o ajuste |
| 22/12/2026 | O Rafael escolhe o diário que não esquece, começando por dois Teseus no mundo normal, com até 1.400 consultas |
| 22/12/2026 | Diário completo no mundo normal: 1.110 consultas. H e I passam pela regra escrita, mas só pela água. O trabalho para até o Rafael escolher o próximo teste |
| 22/12/2026 | O Rafael aprova o diário completo no invertido e, se o plano mandar, o embaralhado, com até 1.400 consultas cada. Parar se a semana do plano passar de 35% |
| 22/12/2026 | Diário completo no invertido e embaralhado: 2.235 consultas. A etapa 2 não cumpre o critério na segunda tentativa: 3 quedas de 4 na frase das mensagens embaralhadas. O critério não muda, e o trabalho para até o Rafael escolher |
| 23/12/2026 | O Rafael escolhe a C com condições: a etapa 2 não cumpriu o critério, e seguir para a etapa 3 é uma exceção dele, porque as trocas só precisam de Teseus que tenham aprendido. Prova nova em C, J e B, com a definição de "aprendeu" escrita antes e corrigida pelo cético. Limite de 700 consultas, parando antes da primeira troca |
| 23/12/2026 | Prova nova: 270 consultas. B passou, C caiu e J ficou em dúvida por uma frase. O Plank foi criado e testado sem IA. O trabalho para até o Rafael escolher entre B e J |
| 23/12/2026 | O Rafael escolhe o Teseu B para a medida da variação e as trocas |
| 23/12/2026 | Variação de B sem troca: 420 consultas, 690 das 700 no total. As três cópias chegaram ao fim com a azul em 2 de 2. O trabalho para antes da primeira troca, com o plano escrito, até o OK do Rafael |
| 23/12/2026 | O Rafael aprova a primeira troca inteira, com a medida nova (a ação faz a prova sozinha) e até 540 consultas novas |
| 23/12/2026 | Primeira troca feita com 510 consultas: a ação nova de B aprendeu a regra da azul ouvindo as outras, 3 de 3. A etapa 3 fecha, e o trabalho para antes da etapa 4 |
| 23/12/2026 | O Rafael aprova o plano das duas ordens de troca, com até 2.800 consultas, parando depois do passo 2 |
| 23/12/2026 | Duas ordens de troca: 2.600 consultas. A medida nova funciona, e o veredito é "não ficou claro" (4 de 6 na A, 1 de 6 na B). A regra não muda. O trabalho para até o Rafael escolher o próximo passo |
| 23/12/2026 | O Rafael aprova a última rodada do experimento: 3 cópias sem troca, com até 1.300 consultas. Qualquer resultado encerra o experimento |
| 23/12/2026 | Decisão do Rafael: só nesta rodada, a parada automática da semana do plano sobe de 35% para 45%. No fim, volta a 35% |
| 23/12/2026 | Cópias sem troca: 1.160 consultas. 3 de 3 voltaram a comer a azul no molhado: o tempo já basta para o Teseu voltar a errar |
| 23/12/2026 | Decisão do Rafael: o experimento termina aqui. A etapa 4 fica como exploratória: NÃO cumpriu o "pronto quando", e o critério não muda. O que não foi feito vai para "Para depois" |
| 23/12/2026 | A parada automática da semana do plano voltou a 35%, como o Rafael tinha decidido |
| 24/12/2026 | O Rafael aprova o plano do site e as 3 perguntas, e pede a origem do projeto e uma página animada |
| 24/12/2026 | Site pronto, com três partidas gravadas. O cético achou um número errado (21,0 contra 20,0 misturava duas médias) e limites faltando. Corrigido no site e aqui |
| 24/12/2026 | O Rafael acha a primeira versão do site "meia boca" e pede menos texto, nada sobre o processo, letras novas, animações melhores e partidas mais claras. Site refeito: o navio troca as tábuas uma a uma, as cinco tábuas viram o Teseu, e cada partida mostra só 3 ou 4 momentos |
| 24/12/2026 | O Rafael gosta do site novo, mas acha que as etapas 2 e 4 em aberto tiram credibilidade. O site passa a dizer o que ficou aberto em cada uma, e o plano de uma terceira tentativa da etapa 2 fica escrito, à espera do OK. Nada foi rodado |
| 24/12/2026 | Decisão do Rafael: deixar as etapas 2 e 4 como estão, sem a terceira tentativa. O critério não muda, e o experimento continua encerrado |
| 24/12/2026 | A pedido do Rafael, o fim do site vira uma conclusão, com um pop-up ao lado: tudo o que não foi testado e por quê. Saem as linhas sobre as gravações e a autoria |
| 24/12/2026 | A pedido do Rafael, os três slides de resultado ficam mais diretos: uma conclusão, o número com o que ele conta e um limite. Os outros limites vão para o pop-up, separados por descoberta |
| 24/12/2026 | O Rafael escolhe separar o Plank do Teseu, em vez de só documentar como estava. O Plank passa a servir para qualquer agente feito de partes. Nenhum resultado mudou e nenhuma consulta foi feita |
| 24/12/2026 | O Rafael testa o site com pessoas de fora e conta que deu tudo certo. As respostas, palavra por palavra, não foram anotadas aqui |
| 24/12/2026 | O Rafael desiste do vídeo curto: acha que não compensa. O projeto termina com o site, o repositório e o LinkedIn |
| 24/12/2026 | O repositório ganha um README na entrada e a licença MIT. Continua privado |
| 24/12/2026 | O Rafael decide publicar o site no Vercel. Vão ao ar só a página e a imagem de capa. O repositório continua privado |
| 24/12/2026 | O Rafael publica o site em https://cerebro-teseu.vercel.app/ e abre o repositório |
| 24/12/2026 | O Rafael decide pôr o projeto só na área de Projetos do LinkedIn, sem post. O README ganha um banner (`site/banner.png`) |
| 24/12/2026 | O Rafael não gosta do banner novo: o README volta à capa original (`site/capa.png`) |
| 24/12/2026 | O Rafael usa só o site como mídia no LinkedIn. O fim do site ganha um link "Ver o código", que leva ao repositório |
| 24/12/2026 | O link "Ver o código" está no ar. O Rafael enviou a página à mão para a cópia que o Vercel usa |
| 24/12/2026 | O Rafael põe o projeto na área de Projetos do LinkedIn e encerra o projeto |
| 24/12/2026 | Revisão final: site e testes em ordem, com um defeito pequeno no celular (ver "Próximo passo"). O Rafael desconecta o Vercel do GitHub e apaga a cópia `cerebro-teseu`. Fica um repositório só |
