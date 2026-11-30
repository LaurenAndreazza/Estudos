# Aula 02 — Gramáticas, EBNF e Precedência na AST

> **Nota:** o PDF da Aula 02 não estava na pasta, mas **ela cai na Prova G2** (Exercícios 3 e 4 da Lista G2!). Este resumo cobre exatamente o que é cobrado.

---

## O que foi ensinado

### 1. BNF e EBNF (Notação para escrever a sintaxe de linguagens)
Uma gramática formal define quais sequências de símbolos são válidas em uma linguagem usando **símbolos terminais** (literais fixos, como `"+"`, `numero`) e **não-terminais** (regras como `expressao`, `termo`, `fator`).

Na **EBNF** (norma **ISO/IEC 14977**), usamos símbolos especiais para evitar recursão excessiva:

| Símbolo EBNF | Significado | Exemplo |
| :---: | :--- | :--- |
| `=` | Definição da regra ("é definido como") | `expressao = termo ;` |
| `,` | Concatenação ("seguido de") | `a , b` |
| `\|` | Alternativa ("ou") | `"+" \| "-"` |
| `{ ... }` | **Zero ou mais repetições** (0, 1, 2, ...) | `{ ("+" \| "-") , termo }` |
| `[ ... ]` | **Opcional** (0 ou 1 vez) | `[ "-" ] , numero` |
| `( ... )` | Agrupamento | `( "+" \| "-" )` |
| `"..."` ou `'...'` | Terminal literal | `"+"`, `"("` |
| `(* ... *)` | Comentário | `(* regra de soma *)` |
| `;` | Fim da regra | |

### 2. Árvore Sintática Abstrata (AST) e Precedência
Para evitar **ambiguidade** (como `2 + 3 * 4` poder significar `(2 + 3) * 4 = 20` ou `2 + (3 * 4) = 14`), estratificamos a gramática em níveis:

```text
expressao -> expressao "+" termo | termo
termo     -> termo "*" fator     | fator
fator     -> numero | "(" expressao ")"
```

- **Precedência = Profundidade:** quanto **mais fundo** na gramática está um operador, **mais forte** ele liga (é avaliado **primeiro**).
- Na entrada `2 + 3 * 4`:
  - `*` está em `termo` (mais fundo) → agrupa primeiro (`3 * 4 = 12`).
  - `+` está em `expressao` (mais raso) → fica na **raiz da AST** (avaliado por último: `2 + 12 = 14`).

```mermaid
graph TD
    plus["+ (raiz — avaliado por último)"] --> two["2"]
    plus --> mult["* (mais fundo — avaliado primeiro)"]
    mult --> three["3"]
    mult --> four["4"]
```

---

## O que você precisa saber para a prova

- **Decore os 4 símbolos de EBNF:** `{ }` = **zero ou mais**, `[ ]` = **opcional**, `" "` = **literal**, `(* *)` = **comentário**.
- **Regra de ouro da AST:** quem tem **maior precedência** (`*`, parênteses) fica **mais fundo** na árvore; quem tem **menor precedência** (`+`, `-`) fica **mais perto da raiz**!
- **Pegadinha clássica:** na pergunta *"qual operador fica na raiz da AST de `2 + 3 * 4`?"*, muita gente marca `*` achando que "raiz = o mais importante". **Errado!** Raiz = o que é resolvido **por último** (`+`), resultando em `14`.
