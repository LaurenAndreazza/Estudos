# Aula 03 — O Núcleo Funcional: Cálculo Lambda, Escopo, Ambientes e Closures

> **Pergunta guia da aula:** *"Quando encontro um nome no código, onde está o valor dele?"*

## O que foi ensinado

### 1. Cálculo Lambda (Alonzo Church, 1936)
Linguagem mínima com **apenas 3 construtores** — e mesmo assim é **Turing-completa**:
- `x` — variável
- `λx. termo` — abstração (definir função)
- `termo termo` — aplicação (chamar função)

**Variáveis ligadas vs. livres:**
- **Ligada:** tem um `λ` acima dela que a introduz.
- **Livre:** nenhum `λ` acima a introduz; vem de fora (do ambiente).
- Exemplo: em `λx.(x y)` → **`x` é ligada**, **`y` é livre**.

**β-redução (única regra de computação):**
$$(\lambda x.\, M)\, N \;\to\; M[x := N]$$
Exemplo: `((\lambda x.\lambda y. x)\, a)\, b \;\to\; (\lambda y. a)\, b \;\to\; a`.
- **Forma normal:** termo onde não há mais nada para reduzir. (Nem todo termo tem forma normal: `Ω` reduz para si mesmo para sempre.)
- **α-conversão:** renomear parâmetro ligado (`λx.x = λz.z`) para evitar **captura de variável livre** durante a substituição.

### 2. Ordens de Avaliação
- **Ordem Normal (lazy / fora-para-dentro):** reduz de fora para dentro; só avalia o argumento se precisar. **Sempre encontra a forma normal se ela existir.** (Haskell usa *call-by-need* = lazy + memoização.)
- **Ordem Aplicativa (eager / dentro-para-fora):** avalia os argumentos *antes* de aplicar a função. Padrão em Python, Java, C, JS.
- **Exemplo separador:** `(λx.a) Ω` → Ordem normal devolve `a` em 1 passo; ordem aplicativa entra em loop infinito.

### 3. Ambientes, Escopo Léxico vs. Dinâmico e Tempo de Vida
- **Ambiente:** cadeia de quadros (local → função externa → módulo → builtins). **Sombreamento (*shadowing*):** nome interno esconde o externo sem apagá-lo.
- **Escopo Léxico (estático):** procura o nome onde a função foi **escrita/definida** (padrão moderno; garante raciocínio local).
- **Escopo Dinâmico:** procura o nome na pilha de **quem chamou** (hoje só como exceção: `this` em JS, `parameterize` em Racket, variáveis de ambiente).
- **Escopo ≠ Tempo de vida:** escopo = *onde* o nome é visível; tempo de vida = *por quanto tempo* o valor vive na memória.

### 4. Closures ("Receita + Mochila")
- **Definição:** par operacional **(código + ambiente capturado)**. É como a linguagem implementa variáveis livres.
- **Captura em laço (o bug mais famoso de Python/JS!):**
  ```python
  fs = [lambda: i for i in range(3)]
  [f() for f in fs]   # Resultado: [2, 2, 2]  (todas compartilham a MESMA célula i!)

  # Correção (cria 1 célula por iteração):
  fs = [lambda i=i: i for i in range(3)]
  [f() for f in fs]   # Resultado: [0, 1, 2]
  ```

---

## O que você precisa saber para a prova

### Frases-mantra do professor
- *"Alfa-conversão não muda a função; muda o apelido para impedir captura de variável."*
- *"Escopo léxico pergunta: 'onde isso foi definido?'. Escopo dinâmico pergunta: 'quem me chamou?'."*
- *"A closure é uma função que não esquece o bairro onde nasceu."*

### Pegadinhas clássicas
1. **Em `λx.(x y)`:** `x` é ligada, `y` é livre (não inverta!).
2. **`((λx.λy.x) a) b`:** reduz para **`a`** (a função `λx.λy.x` escolhe o primeiro argumento e ignora o segundo!).
3. **`[lambda: i for i in range(3)]`:** devolve **`[2, 2, 2]`**, NÃO `[0, 1, 2]`, porque a closure captura a **célula/referência** da variável `i`, não o valor congelado na iteração!
4. **Closure ≠ Lambda:** lambda é só sintaxe de função anônima; closure é o par *código + ambiente capturado*.
