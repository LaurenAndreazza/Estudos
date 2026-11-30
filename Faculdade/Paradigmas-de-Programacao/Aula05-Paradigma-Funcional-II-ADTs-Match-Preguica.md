# Aula 05 — Paradigma Funcional II: Tipos Algébricos (ADTs), Pattern Matching, Currying e Preguiça

## O que foi ensinado

### 1. Tipos Algébricos de Dados (ADTs) e Cardinalidade
Um tipo é um conjunto de valores possíveis, e sua **cardinalidade** (`|T|`) é quantos valores diferentes cabem nele:
- **Tipo Produto ("E" → multiplica `×`):** guarda A **E** B juntos (`dataclass`, `tuple`, `NamedTuple`).
  - `|tuple[bool, bool]| = 2 × 2 = 4`
- **Tipo Soma ("OU" → soma `+`):** é A **OU** B, nunca os dois; cada variante carrega **só os campos que fazem sentido nela** (`Union[Rascunho, Enviado, Entregue]` em Python; `data Forma = Circulo Double | Retangulo Double Double` em Haskell).
  - `|Optional[T]| = |T| + 1` (pois é `T` **OU** `None`). Ex.: `|Optional[bool]| = 2 + 1 = 3`.

**Tornar estados inválidos irrepresentáveis:**
- *Modelagem fraca:* 1 classe com `status: str` e campos `Optional` (permite `status="rascunho"` com `nota=5` — gera dezenas de estados impossíveis que exigem `if`s por todo lado).
- *Modelagem forte:* `Pedido = Union[Rascunho, Enviado, Entregue]` com `@dataclass(frozen=True)`. Como o campo `nota` **só existe em `Entregue`**, é impossível dar nota a um `Rascunho` — o próprio tipo proíbe!
- **Erro como valor:** `Resultado = Union[Ok, Erro]` (`Either` em Haskell, `Result` em Rust, `{:ok, v}` / `{:error, m}` em Elixir).

### 2. Pattern Matching (Casamento de Padrões)
- É o **dual do construtor**: enquanto o construtor monta o valor, o `match` verifica o **formato** e **desmonta** (extrai os campos) num só passo.
- Recursos em Python 3.10+: alternativas (`|`), padrões aninhados (`Neg(Neg(a))`), guardas (`if v < 0`), curinga (`case _:`).
- **Exaustividade (Regra da casa em Python):** sempre terminar o `match` com `case _: raise ValueError(...)`.

### 3. Currying, Aplicação Parcial e Composição
- **Currying:** transformar `f(a, b, c)` em `f(a)(b)(c)` (cada chamada recebe 1 argumento e devolve uma closure esperando o próximo).
- **Aplicação parcial (`functools.partial`):** fixa alguns argumentos para especializar funções sem duplicar código (`reais = partial(formatar, 'R$ ', 2)`).

### 4. Avaliação Preguiçosa (*Lazy*) vs. Ansiosa (*Eager*)
- Analogia: *streaming* (preguiçoso) vs. *baixar o filme inteiro* (ansioso).
- Em Python: `[x*2 for x in range(5)]` (lista = ansiosa) vs. `(x*2 for x in range(5))` (gerador = preguiçoso).
- **Vantagens:** calcula só os `k` itens consumidos; permite **sequências infinitas** (`yield`).
- **Custo / Perigo — Thunks e `space leak`:** cálculos adiados acumulam **thunks** (promessas de cálculo + ambiente) na memória. Uma cadeia longa de thunks faz a memória crescer linearmente (*space leak*) e pode estourar a pilha ao ser forçada!

---

## O que você precisa saber para a prova

### Fórmula de bolso da Cardinalidade (cai muito!)
Leia o tipo em voz alta trocando **"E"** por `×` e **"OU"** por `+`:
- `|bool| = 2`
- `|tuple[bool, bool]|` = $2 \times 2 = \mathbf{4}$
- `|Optional[bool]|` = $2 + 1 = \mathbf{3}$
- `|Optional[tuple[bool, bool]]|` = $(2 \times 2) + 1 = \mathbf{5}$
- `|tuple[bool, Optional[bool]]|` = $2 \times 3 = \mathbf{6}$

### Frases-mantra do professor
- *"'E' multiplica, 'OU' soma. Daí o nome 'algébrico'."*
- *"Torne os estados inválidos irrepresentáveis."*
- *"Preguiça é uma aposta sobre que fração do resultado será usada."*

### Pegadinhas clássicas
1. **ADT ≠ Enum:** enum só tem rótulos; tipo soma carrega **campos diferentes** em cada variante.
2. **`match` ≠ `switch`:** `switch` só compara valores; `match` verifica o formato e **desestrutura** o dado.
3. **Preguiça NÃO é sempre mais rápida nem gasta menos memória:** pode gerar **space leak** por acúmulo de thunks!
