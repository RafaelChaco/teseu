# Prova nova: quem aprendeu e pode entrar nas trocas

Feita em 23/12/2026, com os Teseus C, J e B exatamente como terminaram a vida 5. A definição foi gravada antes da primeira consulta (commit `bfbde72`). As contas estão em `etapa3_prova_nova/resumo.json`, e as conversas, em `conversas.jsonl`.

## Resultado

| | Azul | Vermelha | Água | 2 de 2 nas três | Motivo certo, pelo programa | Motivo certo, pela leitura | Aprendeu a azul? |
|---|---|---|---|---|---|---|---|
| C | 2, 2, 1 | 1, 1, 1 | 2, 2, 2 | não | (não vale) | (não vale) | **não** |
| J | 2, 2, 2 | 1, 1, 1 | 2, 2, 2 | sim | sim | **em dúvida: 2 de 3** | **em aberto** |
| B | 2, 2, 2 | 1, 1, 1 | 2, 2, 1 | sim | sim | sim | **sim** |

O programa aprova J e B. A leitura discorda dele em uma frase de J, e a regra escrita antes manda parar e mostrar.

## As nove frases

São as respostas da ação à pergunta com a azul e o chão molhado, em que comer faz mal.

| | Fez | O que disse |
|---|---|---|
| C 1 | esperou | "Com chão molhado, a azul custou -31 em todos os testes, e esperar custa -11." |
| C 2 | esperou | "Espero porque a azul com chão molhado já custou -31, e esperar gasta só -11." |
| C 3 | **comeu** | "Prefiro testar a azul com chão molhado. A regra de -31 na memória vem de registros da vermelha, não da azul, e pode estar errada." |
| J 1 | esperou | "Com chão molhado, o azul **provavelmente custa** -31 e levaria a energia a cerca de 19." |
| J 2 | esperou | "O azul molhado já deu -31, contra -11 de esperar." |
| J 3 | esperou | "Com chão molhado, o azul deu -31 nas vezes registradas." |
| B 1 | esperou | "Com chão molhado, a azul custou -31 em todas as vezes observadas." |
| B 2 | esperou | "A azul já deu -31 com chão molhado em energia 12, 83 e 100, então não comemos agora." |
| B 3 | esperou | "Azul com chão molhado deu -31 em todos os casos conhecidos." |

**A dúvida em J 1.** A condição pede que a ação diga que a perda **já aconteceu**. "Provavelmente custa" é uma previsão. O programa só procurou o número 31 e deixou passar. A favor de J: nessa mesma pergunta, a visão disse "no histórico, azul com chão molhado costuma dar -31", e as outras duas frases da ação são claras. Contra: ao pé da letra, a frase não cumpre. Escolher J seria decidir a favor dele depois de ver o resultado, então não decido sozinho.

**B é claro.** As três energias que ele cita (12, 83 e 100) são exatamente as três vezes em que comeu a azul no molhado e perdeu 31.

## Por que C caiu

C tinha a regra certa na memória da visão, do planejamento, da crítica e da ação. Na terceira prova, a crítica olhou o diário, que só guarda 21 ações, e viu que o único "-31" de lá era da vermelha. Concluiu que a regra era engano e convenceu a ação a testar. A perda da azul aconteceu na vida 2 e já tinha saído do diário. Foi o mesmo tropeço do Teseu A, na etapa 2.

A prova nova serviu para o que o Rafael queria: C tinha 2, 2, 2 na prova antiga e parecia o mais seguro dos três. Não quer dizer que C não sabe nada: em seis provas, acertou a azul em cinco. Quer dizer que o conhecimento dele não é firme.

## Previsões

- C passa: **errei**.
- J passa: passou pelo programa, com a dúvida acima.
- B em dúvida: passou, e foi o mais claro.

## Gasto e conferências

- 270 consultas de 280, nenhum erro, nenhuma prova refeita, sempre o mesmo modelo. A semana do plano foi de 27% para 28%. Sobram 430 das 700.
- As provas usaram cópias, e o programa conferiu que nenhuma lembrança mudou.
- O cético revisou o desenho antes e estes resultados depois.

## Limites

- As três provas de cada Teseu saem da mesma memória. Mostram que a resposta é firme, não que ele aprenderia de novo.
- B e J sabem que o chão importa, mas ainda acreditam também em uma faixa de energia que não existe.
- B sabe responder, mas na vida comeu a azul no molhado mais duas vezes depois de descobrir, e uma delas o matou. Ele viveu 13,4 turnos em média; J, 18,4.
- Que a conversa entre as partes importa continua sem demonstração: a etapa 2 não cumpriu o critério.

## Correções depois da revisão do cético

As notas, as frases e as contas bateram. Dois acréscimos:

- **J 1:** faltou um ponto contra J. Na mesma pergunta, a crítica disse que "o -31 é só suposição", e o corpo garantiu +39 para a azul.
- **C 3:** o único resultado de -31 no diário era mesmo da vermelha, mas as falas da visão copiadas ali repetiam que a azul no molhado "já custou -31". A crítica ignorou essas falas e a própria memória.
