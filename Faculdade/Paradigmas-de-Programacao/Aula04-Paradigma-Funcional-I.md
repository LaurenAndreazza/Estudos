# Aula 04 — Paradigma Funcional I: Funções Puras, Imutabilidade, `map`/`filter`/`reduce` e Recursão

## O que foi ensinado

### 1. Funções Puras, Transparência Referencial e Efeitos Colaterais
- **Função pura:** mesma entrada → sempre mesma saída; **não** altera nada fora dela (analogia: *calculadora* vs. *caixa eletrônico*).
- **Transparência referencial ("Teste da troca"):** poder trocar qualquer chamada pelo seu valor de retorno sem mudar o programa (`dobro(3) + dobro(3)` ≡ `6 + 6`).
- **Efeito colateral:** qualquer coisa além do retorno — alterar lista/objeto recebido (`.sort()`, `.append()`), alterar variável global, I/O (`print`, arquivo, banco), ler relógio/`random`.
  - `xs.sort()` = **impuro** (muta `xs`). `sorted(xs)` = **puro** (cria lista nova).
  - **Cache (`@lru_cache`)** só é seguro em funções puras!

### 2. Imutabilidade e Aliasing
- **Imutabilidade:** criar nova versão em vez de apagar/alterar a antiga (`{**aluno, "nota": 8}`, `[*notas, 8]`).
- **Aliasing:** `b = a` não copia — são "duas chaves do mesmo apartamento".
- Em Python: **Mutáveis** = `list`, `dict`, `set`; **Imutáveis** = `int`, `float`, `str`, `tuple`.
- **Mutação local** (variável que nasce e morre dentro da função, invisível de fora) **não** é efeito colateral!

### 3. A Esteira `map`, `filter` e `reduce`
| Função | Papel na linha de produção | O que faz | Tamanho da saída |
| :--- | :--- | :--- | :--- |
| **`map(f, xs)`** | Pintura / Transformador | Transforma cada elemento | **Igual** à entrada |
| **`filter(pred, xs)`** | Inspetor | Mantém só quem passa no critério (sem alterar valores) | **Menor ou igual** |
| **`reduce(f, xs, ini)`** | Caixa registradora | Acumula tudo em um único valor (`foldl`) | **1 valor só** |

### 4. Recursão, Recursão de Cauda e TCO
- **Recursão comum:** ainda existe alguma operação pendente *depois* que a chamada recursiva retorna:
  ```python
  def fat(n):
      return 1 if n == 0 else n * fat(n - 1)  # ainda falta multiplicar por n!
  ```
- **Recursão de cauda:** a chamada recursiva é a **última coisa feita**, sem nenhum operador em volta (usa um **acumulador**):
  ```python
  def fat(n, ac=1):
      return ac if n == 0 else fat(n - 1, n * ac)  # nada em volta!
  ```
- **TCO (*Tail Call Optimization*):** reaproveita o mesmo frame da pilha em chamadas de cauda.
  - **Racket e Elixir/Erlang:** **têm TCO**.
  - **CPython (Python) e Java:** **NÃO têm TCO!** Mesmo em forma de cauda, cada chamada empilha um frame e estoura o limite padrão (~1000) com `RecursionError`.

### 5. Arquitetura "Núcleo Puro, Casca Impura"
- **Cozinha (núcleo puro):** toda a lógica e cálculos (fácil de testar com `assert`).
- **Salão (casca impura):** `print`, banco de dados, rede, relógio — isolados nas bordas.

---

## O que você precisa saber para a prova

### Frases-mantra do professor
- *"map transforma, filter seleciona (inspetor), reduce acumula."*
- *"Existe alguma conta DEPOIS da chamada recursiva? Se sim, não está em cauda."*
- *"Cálculos no núcleo, efeitos na borda."*

### Pegadinhas clássicas
1. **Por que `soma_ate(10_000)` dá `RecursionError` mesmo em recursão de cauda em Python?** → Porque o **CPython não implementa TCO**: cada chamada empilha um frame e o limite padrão é 1000!
2. **Variável local mutada dentro de um `for`:** **não** torna a função impura se ninguém de fora consegue observar.
3. **`filter` não altera os elementos** — só deixa passar os que retornam `True`.
