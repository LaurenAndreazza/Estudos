# Aula 12 — Paradigma Lógico I: Fatos, Regras, Unificação e Resolução SLD (Prolog)

## O que foi ensinado

### 1. Equação de Kowalski (1979)
$$\text{Algoritmo} = \text{Lógica} + \text{Controle}$$
- **Lógica:** fatos e regras escritos por você (*o que é verdade*).
- **Controle:** estratégia de busca executada automaticamente pelo Prolog (*como encontrar*).

### 2. Sintaxe e As 3 Peças do Prolog
- **Fato:** `pai(joao, pedro).` (sempre verdade).
- **Regra:** `avo(X, Z) :- genitor(X, Y), genitor(Y, Z).`
  - `:-` lê-se **"se"** | `,` lê-se **"e"** | `;` (ou múltiplas regras) lê-se **"ou"**.
  - Lê-se: *"X é avô de Z **se** X é genitor de algum Y **e** Y é genitor de Z"*.
- **Consulta:** `?- avo(A, lucas).`
- **Convenção crucial:** `minúscula` = átomo/constante (`joao`); `Maiúscula` = variável (`X`, `A`). Toda cláusula termina com `.`.
- **Predicados são relações, não funções:** funcionam em múltiplas direções (achar avós de Lucas ou netos de João).

### 3. Unificação (`=`) e os 4 "Iguais" do Prolog
**Unificação** acha valores para variáveis que tornam dois termos estruturalmente iguais — e funciona **nos dois sentidos** (`f(X, b) = f(a, Y)` → `X = a, Y = b`; mas `f(X, X) = f(a, b)` → `false`).

| Operador | O que faz | Exemplo | Resultado |
| :---: | :--- | :--- | :--- |
| **`=`** | **Unifica forma/estrutura** (NÃO calcula!) | `3 = 1 + 2` | **`false`** (`1 + 2` é árvore, não `3`!) |
| **`is`** | **Avalia aritmética** (lado direito precisa estar instanciado) | `X is 1 + 2` | `X = 3` |
| **`=:=`** | Compara **valores numéricos** avaliados | `1 + 2 =:= 3` | `true` |
| **`==`** | Compara termos **literalmente**, sem unificar | `X == Y` | `false` |

### 4. Como o Prolog Executa (Resolução SLD)
1. **Cláusulas:** tentadas **de cima para baixo**.
2. **Objetivos (no corpo da regra):** resolvidos **da esquerda para a direita**.
3. **Estratégia:** **busca em profundidade (DFS)** com **backtracking** (volta atrás quando falha).
- **Depuração (`trace` — 4 portas):** `CALL` (tenta), `EXIT` (conseguiu), `REDO` (tenta alternativa), `FAIL` (falhou).
- **Recursão segura:** **caso base primeiro**, chamada recursiva **por último** (recursão à esquerda causa loop infinito!). Em grafos, manter lista de `Visitados` para evitar ciclos.

---

## O que você precisa saber para a prova

### Frases-mantra do professor
- *"Algoritmo = Lógica + Controle."*
- *"`=` não faz contas."*
- *"`false` = não sei provar."*
- *"A ordem em que você escreve muda o que o Prolog faz."*

### Pegadinhas clássicas
1. **`?- 3 = 1 + 2.` → `false`!** Porque `=` unifica a **forma/árvore** (`+(1, 2)` ≠ `3`), não faz aritmética!
2. **Ordem de execução:** cláusulas **de cima para baixo**, objetivos **da esquerda para a direita**, busca em **profundidade** com backtracking.
3. **Recursão à esquerda** (`anc(X,Y) :- anc(X,Z), genitor(Z,Y).`) entra em **loop infinito**.
4. **`is` quebra reversibilidade:** se o lado direito tiver variável livre (`3 is X + 1`), dá erro de instanciação.
