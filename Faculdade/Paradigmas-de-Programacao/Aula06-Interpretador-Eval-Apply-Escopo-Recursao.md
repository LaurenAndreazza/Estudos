# Aula 06 — O Interpretador: `eval`, `apply`, Ambientes, Escopo e Recursão

> **Pergunta-guia da aula:** *"Onde esse nome foi definido?"*

## O que foi ensinado

### 1. Pipeline e AST (9 construtores)
`Programa (texto) → AST (9 construtores) → eval → apply → Valor (int, bool ou Closure)`
- Os 9 construtores: `Num`, `Bool`, `Var`, `Prim`, `Se`, `Let`, `Lam`, `App`, `LetRec`.
- **`Closure` NÃO é nó da AST** — é o **valor** retornado ao avaliar `Lam(param, corpo)`, contendo `(param, corpo, ambiente_de_definicao)`.

### 2. `eval` e `apply` (mutuamente recursivos)
- `eval(e, amb)`: um `case` no `match` para cada construtor da AST.
- `apply(fun, arg)` em 3 passos:
  ```python
  def aplicar(fun, arg):
      if not isinstance(fun, Closure):
          raise TypeError("não é função")
      novo = fun.ambiente.estender(fun.param, arg)  # <-- LINHA DECISIVA!
      return avaliar(fun.corpo, novo)
  ```

### 3. Escopo Estático (Léxico) vs. Dinâmico — O Teste Decisivo
```text
let x = 10 in
  let f = λy. x + y in   # x é variável livre; f guarda x=10 na closure
    let x = 100 in       # sombreia x
      f 1
```
- **Escopo estático (léxico):** `apply` estende **`fun.ambiente`** (onde `f` foi **definida**) → resultado **`11`**.
- **Escopo dinâmico:** `apply` usaria o ambiente de **quem chamou** → resultado **`101`**.
- **Variável livre:** ponto onde o modelo de escopo importa! (Em funções fechadas sem variáveis livres, os dois escopos dão o mesmo resultado.)

### 4. Forma Especial (`Se` / `if`)
- `if 1 > 0 then 42 else (1/0)` devolve `42` porque `if` é **forma especial** (curto-circuito: só avalia o ramo escolhido). Se fosse função comum, avaliaria `1/0` antes e quebraria com `ZeroDivisionError`.

### 5. Recursão (`letrec`) e "Criar o Lugar Antes do Valor"
- `let fat = λn. ... fat(n-1)` falha porque a closure captura o ambiente *antes* de `fat` existir.
- **`letrec` em 4 passos:** (1) cria lugar vazio `novo = amb.estender(nome, None)`, (2) cria `closure = avaliar(fun, novo)` capturando `novo`, (3) preenche `novo.definir(nome, closure)`, (4) avalia `corpo` em `novo`.
- **Combinador Y:** prova que recursão existe até só com lambdas anônimas (sem precisar da sintaxe `letrec`).
- **Índices de De Bruijn:** substituem nomes por distância em quadros (`idx 0`, `idx 1`) porque resolver `Var` é a operação mais frequente num interpretador.

---

## O que você precisa saber para a prova

### Frases-mantra do professor
- *"Um interpretador é uma semântica operacional executável."*
- *"Se seu interpretador devolve 101, ele implementa outra linguagem."*
- *"A solução da recursão é criar o lugar antes do valor."*

### Pegadinhas clássicas
1. **Qual ambiente `fun.ambiente` representa em `apply`?** → O **ambiente em que a função foi definida**, guardado na closure (garante escopo estático/léxico).
2. **Teste `let x=10 in let f=λy.x+y in let x=100 in f 1`:** em escopo estático dá **`11`** (em dinâmico daria `101`).
3. **`if` NÃO é função comum:** é **forma especial** para evitar avaliar o ramo não escolhido.
4. **Recursão NÃO precisa de atribuição na linguagem-alvo:** `letrec` / combinador Y funcionam em linguagens puras.
