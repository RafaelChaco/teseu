# Revisão do cético antes dos testes do mundo normal e das mensagens embaralhadas

Feita em 22/12/2026, sobre a análise de B e C e o rascunho dos dois testes (commit `8b9c829`), antes de qualquer consulta. Conferi os pontos que mudaram o texto.

**Vereditos:** a análise de B e C é válida, com frases a corrigir. Nenhum dos dois testes está invalidado.

| Achado | O que foi feito |
|---|---|
| Vida 1 com 21 turnos "não dá para medir", mas o texto não dizia a consequência | Agora diz: a frase não foi demonstrada, e a etapa não cumpre |
| A regra das quatro quedas quase não acusa piora falsa (cerca de 1%), mas perde piora real. Com queda de 1 ponto e 3 turnos, só acusa em 31% das vezes; com 2 pontos e 8 turnos, em 92% | Regra mantida. "Não piorou" virou "não mostrou piora", e as chances entraram no texto |
| No mundo normal, a azul sai 2 de 2 sem memória em 4 de 12 provas. Um Teseu sem memória tiraria 2 em duas de três em cerca de 26% das vezes | Quem já acertava antes de viver não ganha a metade da prova |
| As frases 1 e 3 podem se cumprir por sorte: cerca de 12% a 23% e 16%, com D e E juntos | O critério não muda. As chances aparecem ao lado do resultado |
| Sem embaralhar, visão e corpo ainda sugerem ações. E cerca de metade dos planos antigos propõe algo impossível naquela hora | Desenho mantido. O texto diz o que não dá para concluir |
| Se a ação responder algo impossível, vale o plano verdadeiro | O Teseu não muda. Contamos quantas vezes isso acontece |
| As contas do critério não estavam programadas | Criado `organismo/criterio.py`, com testes |

**O que ele tentou e não derrubou:** as 15 vidas refeitas batem com o registro; o Teseu é o mesmo, letra por letra; em 144 mensagens entregues, nenhuma vazou do turno atual, da prova ou do futuro; as consultas cabem em 700 por Teseu.
