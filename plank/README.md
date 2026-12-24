# Plank

O Plank é o "salvar jogo" de um agente de IA feito de várias partes. Com ele, você:

- **salva** o agente inteiro em um arquivo;
- **carrega** cópias iguais dele;
- **troca** uma parte por outra em branco, que não lembra nada;
- **compara** duas vidas e acha a primeira decisão diferente.

Serve para perguntas como: "se esta parte esquecer tudo, o que muda no que o agente faz?"

O nome vem das tábuas (*planks*) do navio de Teseu, que foram trocadas uma a uma.

## Antes de começar

Você precisa de duas coisas:

- **Python 3.11 ou mais novo.** Não há mais nada para instalar.
- **A pasta `plank/`** dentro de uma pasta de trabalho. Rode todos os comandos na pasta de trabalho, e não dentro de `plank/`:

```text
minha_pasta/        <- rode os comandos aqui
└── plank/
    ├── LICENSE
    ├── README.md
    ├── __init__.py
    ├── exemplo.py
    └── plank.py
```

Nada aqui consulta IA nem usa a internet. No Windows, se `python3` não funcionar, use `python`.

## 1. Rode o exemplo

O agente do exemplo é um robô de duas partes: os **olhos** contam a cor da porta, e a **decisão** escolhe entrar ou esperar. A porta vermelha dá choque, e ninguém avisou o robô. No lugar da IA há uma regra fixa, então o resultado é sempre o mesmo.

```bash
python3 -m plank.exemplo
```

Você deve ver:

```text
1. O robô vive uma vida e é salvo
   portas: azul, vermelha, azul
   ações:  entrar, entrar, entrar
   a decisão lembra: Deu choque quando a porta é vermelha.
2. Uma cópia igual é carregada
   mesmas memórias e diários: True
3. Em outra cópia, a decisão é trocada
   olhos: em branco = False, igual à salva = True
   decisao: em branco = True, igual à salva = False
4. As duas vivem a mesma vida 2
   portas:  azul, azul, vermelha, azul
   cópia:   entrar, entrar, esperar, entrar
   trocado: entrar, entrar, entrar, entrar
   primeira diferença: turno 2, porta vermelha, esperar x entrar
```

A cópia lembra do choque e espera na porta vermelha. O robô trocado esqueceu e entra de novo. Os turnos são contados a partir do 0, então o turno 2 é a terceira porta.

## 2. Faça você mesmo

Crie o arquivo `passos.py`, na pasta de trabalho:

```python
from plank import carregar, comparar, ler, salvar, trocar
from plank.exemplo import Robo

# Um robô vive uma vida e aprende que a porta vermelha dá choque.
robo = Robo()
robo.viver(["azul", "vermelha"])

# Salvar e carregar uma cópia igual.
salvar(robo, "robo.json", vida=1)
estado = ler("robo.json")
copia = carregar(estado, Robo())
print("cópia igual:", copia.memorias == robo.memorias and copia.diarios == robo.diarios)

# Trocar uma parte. O estado antigo não muda.
novo = trocar(estado, "decisao")
print("memória da decisão:", repr(novo["memorias"]["decisao"]))
print("os olhos não mudaram:", novo["diarios"]["olhos"] == estado["diarios"]["olhos"])

# Os dois vivem a mesma vida 2. Onde decidem diferente?
trocado = carregar(novo, Robo())
portas = ["azul", "vermelha"]
vida_da_copia, vida_do_trocado = copia.viver(portas), trocado.viver(portas)
print(comparar(vida_da_copia, vida_do_trocado, ["porta", "energia"]))

# Salvar o trocado, com a lista de trocas dele.
salvar(trocado, "robo_trocado.json", vida=2, trocas=novo["trocas"])
print("trocas:", ler("robo_trocado.json")["trocas"])
```

Rode:

```bash
python3 passos.py
```

Você deve ver:

```text
cópia igual: True
memória da decisão: ''
os olhos não mudaram: True
{'iguais_ate_ali': 1, 'turno': 1, 'situacao': {'porta': 'vermelha', 'energia': 100}, 'acoes': ['esperar', 'entrar']}
trocas: [{'parte': 'decisao', 'depois_da_vida': 1}]
```

Abra o `robo.json` em um editor de texto: tudo o que faz o robô ser quem é está ali. Para rodar de novo, apague antes o `robo.json` e o `robo_trocado.json`, porque o Plank nunca grava por cima de um salvo.

## 3. Use com o seu agente

O seu agente pode ser de qualquer classe. Ele precisa cumprir esta lista:

1. Ter **`instrucoes`**: um dicionário com o texto fixo de cada parte.
2. Ter **`memorias`**: um dicionário com o que cada parte lembra, em texto. Quem não lembra nada tem `""`.
3. Ter **`diarios`**: um dicionário com uma lista para cada parte. Se o seu agente não usa diário, deixe `[]`.
4. Os três têm **as mesmas partes**, com os mesmos nomes.
5. **Tudo o que ele aprende** fica em `memorias` e `diarios`. O que ficar em outro lugar não é salvo nem trocado.
6. Cada consulta à IA **começa do zero** e recebe só as instruções, a memória e o diário daquela parte. Se a conversa antiga continuar aberta, a parte trocada ainda vai lembrar.
7. Para usar `comparar`, cada turno da vida é um dicionário com a **`acao`** e com o que o agente percebeu **antes** dela.

Um agente pequeno que cumpre a lista. Crie o arquivo `meu_agente.py`:

```python
from plank import carregar, comparar, ler, salvar, trocar


def consultar(instrucoes, memoria, entrada):
    """Troque esta função pela consulta à sua IA. Aqui é uma regra fixa."""
    return "guarda-chuva" if entrada == "nuvens" and "molhei" in memoria else "nada"


class MeuAgente:
    def __init__(self):
        self.instrucoes = {"memoria_do_tempo": "Diga o que levar para a rua."}
        self.memorias = {"memoria_do_tempo": ""}
        self.diarios = {"memoria_do_tempo": []}

    def viver(self, dias):
        turnos, parte = [], "memoria_do_tempo"
        for ceu in dias:
            acao = consultar(self.instrucoes[parte], self.memorias[parte], ceu)
            turnos.append({"ceu": ceu, "acao": acao})
            self.diarios[parte].append(f"{ceu}: levei {acao}")
            if ceu == "nuvens" and acao == "nada":
                self.memorias[parte] = "Saí com nuvens e me molhei."
        return turnos


original = MeuAgente()
original.viver(["sol", "nuvens"])
estado = salvar(original, "meu_agente.json", vida=1, extras={"modelo": "regra fixa"})

novo = trocar(estado, "memoria_do_tempo")
a = carregar(estado, MeuAgente()).viver(["sol", "nuvens"])
b = carregar(novo, MeuAgente()).viver(["sol", "nuvens"])
print(comparar(a, b, ["ceu"]))
print("modelo:", ler("meu_agente.json")["modelo"])
```

Rode:

```bash
python3 meu_agente.py
```

Você deve ver:

```text
{'iguais_ate_ali': 1, 'turno': 1, 'situacao': {'ceu': 'nuvens'}, 'acoes': ['guarda-chuva', 'nada']}
modelo: regra fixa
```

Depois, troque `consultar` pela sua IA e crie as suas partes.

**Cuidado com a IA de verdade:** ela varia sozinha. Duas cópias iguais podem decidir diferente sem nenhuma troca. Antes de dizer que a troca causou a mudança, compare também algumas cópias iguais entre si.

## As ferramentas

| Ferramenta | O que faz | O que devolve |
|---|---|---|
| `salvar(agente, arquivo, vida, trocas=(), extras=None)` | Grava o agente. `vida` é a última que ele viveu. `trocas` é a lista que está em `estado["trocas"]`. `extras` é um dicionário com o que mais você quiser anotar | o estado |
| `ler(arquivo)` | Abre um salvo | o estado |
| `carregar(estado, agente)` | Põe as memórias e os diários salvos em um agente recém-criado | o mesmo agente |
| `trocar(estado, parte)` | Faz outro estado, com a memória e o diário dessa parte em branco. Anota a troca em `trocas` | o estado novo |
| `comparar(uma, outra, situacao)` | Percorre duas vidas até a primeira ação diferente. `situacao` é a lista do que o agente percebe em cada turno | `turno` (contado do 0, ou `None` se não houve diferença), `iguais_ate_ali`, `situacao` e `acoes` |

O **estado** é um dicionário comum, igual ao que está no arquivo: `vidas_vividas`, `trocas`, `instrucoes`, `memorias`, `diarios` e os seus `extras`.

## O que o Plank não faz

- **Não cria nem roda agentes, e não consulta IA.** Isso é com o seu programa.
- **Não troca o modelo de IA nem as instruções.** Trocar uma parte é só apagar o que ela lembra.
- **Não põe em um agente uma parte vinda de outro.** A parte nova entra sempre em branco.
- **Não salva o mundo nem o meio de uma vida.** Salve entre uma vida e outra.
- **Não sabe qual modelo você usou.** Anote em `extras`, porque com outro modelo o agente é outro.
- **Não lembra as trocas sozinho.** Se você salvar um agente trocado sem passar `trocas`, a lista fica vazia, sem aviso.
- **Não diz qual versão é melhor, nem por que decidiram diferente.** `comparar` mostra só a primeira diferença, e não avisa se uma vida durou mais que a outra.
- **Não separa o efeito da troca da variação natural da IA.** Para isso, você precisa de várias cópias.
- **Não protege o arquivo.** Memórias e diários ficam em texto aberto. Olhe o que há neles antes de enviar um salvo a alguém.

## Se der erro

| Aviso | O que aconteceu |
|---|---|
| `No module named 'plank'` | Você não está na pasta de trabalho. Ela é a que contém `plank/` |
| `FileExistsError` | Já existe um salvo com esse nome. Use outro nome, ou apague o antigo se não precisar dele |
| `o agente precisa ter ...`, `... não têm as mesmas partes` | Falta algo da lista da seção 3 |
| `estes nomes já são do Plank` | Um nome em `extras` é igual a um dos nomes do estado. Escolha outro |
| `as instruções mudaram ...` | O texto de alguma parte não é o mesmo de quando o agente foi salvo. O Plank recusa, porque seria outro agente |
| `parte desconhecida` | O nome não existe nesse agente. O aviso mostra as opções |
| `situações diferentes ...` | As duas vidas não aconteceram no mesmo mundo, ou começaram de jeitos diferentes. Dê os mesmos acontecimentos às duas |

## De onde ele veio

O Plank nasceu no projeto O Cérebro de Teseu, em que um organismo de cinco agentes tem as partes trocadas uma a uma. A pasta `plank/` não depende do resto do projeto.

A licença é a MIT: você pode usar, mudar e distribuir, desde que mantenha o arquivo `LICENSE` junto.
