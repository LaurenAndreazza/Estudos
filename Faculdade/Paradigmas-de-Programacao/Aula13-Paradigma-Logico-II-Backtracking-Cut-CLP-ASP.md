# Aula 13 — Paradigma Lógico II: Backtracking, Corte (`!`), Negação, Listas, CLP(FD) e ASP

## O que foi ensinado

### 1. Backtracking e Gerar-e-Testar
- Sempre que há mais de uma cláusula/opção, o Prolog cria um **ponto de escolha**; ao falhar (ou pedir `;` / Next), volta ao último ponto de escolha (DFS, cima→baixo, esq→dir).
- Exemplo: 2 `entrada` (`salada`, `sopa`) × 2 `prato` (`massa`, `peixe`) = **4 respostas**, sendo a 1ª **`E = salada, P = massa`**.
- **Gerar e testar:** `between(1, 10, X), X mod 3 =:= 0` (gera candidatos primeiro, filtra depois!).

### 2. Corte (`!`) e Negação por Falha (`\+`)
- **Corte (`!`):** *"daqui não volto"* — descarta pontos de escolha anteriores na cláusula e impede testar cláusulas seguintes.
  - **Regra de segurança ("Saída só depois do `!`"):**
    ```prolog
    % ERRADO (mentiroso): sit(8, reprovado) dá true!
    sit(N, aprovado) :- N >= 6, !.
    sit(_, reprovado).

    % CORRETO: unifique a saída S DEPOIS do corte!
    sit(N, S) :- N >= 6, !, S = aprovado.
    sit(_, reprovado).
    ```
- **Negação por falha (`\+`):** *"não consigo provar"* (hipótese do mundo fechado).
  - **Ordem obrigatória:** **primeiro ligue a variável, depois negue!** (`ave(X), \+ pinguim(X)` funciona; `\+ pinguim(X), ave(X)` falha se existir qualquer pinguim!).

### 3. Listas (`[Cabeça | Cauda]`)
- `[a, b, c] = [H|T]` → `H = a, T = [b, c]`.
- `[a] = [H|T]` → `H = a, T = []` (**a cauda é sempre uma lista!**).
- `[] = [H|T]` → `false`.

### 4. Prolog × CLP(FD) × ASP (comparação fundamental!)
| Ferramenta | Como funciona | Exemplo clássico da aula |
| :--- | :--- | :--- |
| **Prolog** | Perguntas + busca em profundidade (DFS) | Regras, relações, listas, `concatena/3` |
| **CLP(FD)** (`library(clpfd)`) | **Restrições sobre inteiros** (equações bidirecionais `#=`, `#\=`, `all_different`) | **Idades** (`A #= 2*B, A + B #= 36 → A=24, B=12`) e `SEND + MORE = MONEY` |
| **ASP** (`clingo`) | Calcula **modelos completos (*answer sets*)** com regras de escolha `{...}` e restrições de integridade `:- ...` | **Coloração de grafos** (1 cor por nó, vizinhos de cores diferentes) |

- **Ordem canônica do CLP(FD):** (1) **Domínio** (`[A, B] ins 0..100`) → (2) **Restrições** (`A #= 2 * B`) → (3) **Enumeração** (`label([A, B])`). *(Sem `label`, devolve intervalos pendentes!)*
- **Em ASP:** `{ a; b }.` gera $2^2 = 4$ modelos (incluindo o vazio); regra sem cabeça `:- cond1, cond2.` é **restrição de integridade** ("isso NÃO pode acontecer").

---

## O que você precisa saber para a prova

### Frases-mantra do professor
- *"`!` = 'daqui não volto'. Saída só depois do `!`."*
- *"Primeiro ligue a variável, depois negue."*
- *"Ordem canônica de CLP(FD): domínio (`ins`), restrições (`#=`), `label` por último."*

### Pegadinhas clássicas
1. **Coloração de grafos na Aula 13:** foi o exemplo de **ASP (`clingo`)** (não CLP nem Prolog com corte!).
2. **Idades em CLP(FD):** *"Ana tem o dobro da idade de Bia; juntas têm 36"* → `A = 24, B = 12` (cuidado para não marcar a alternativa invertida `A = 12, B = 24`!).
3. **Backtracking de `refeicao(E, P)`:** 2 × 2 = **4 respostas**; a primeira segue a ordem de cima para baixo (`salada` e `massa`).
