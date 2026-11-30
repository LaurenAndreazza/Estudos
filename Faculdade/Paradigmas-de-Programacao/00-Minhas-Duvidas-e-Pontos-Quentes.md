# 00 — Minhas Dúvidas, Erros e Pontos Quentes da Prova G2

> Este arquivo é atualizado **ao vivo** durante toda a nossa sessão de estudos.  
> Tudo o que te confundir, cada questão que você errar no simulado e cada pegadinha do professor fica registrado aqui para a revisão final de 5 minutos antes da prova!

---

## Mapa Rápido: O que Cai na Prova G2
- **Formato:** 30 questões de múltipla escolha (Contexto + Pergunta + 4 alternativas A/B/C/D).
- **Aulas cobradas na Lista G2:** **Aulas 1 a 8** e **Aulas 12 a 15** *(Aula 16 está resumida como bônus)*.

---

## Top 10 Pegadinhas Clássicas do Professor (para bater o olho antes da prova)

1. **Van Roy (Aula 1):** adicionar estado/exceções/threads = **+ poder de expressão**, **− garantias** (perde reprodutibilidade/raciocínio local).
2. **Sintaxe vs. Semântica vs. Pragmática (Aula 1):** parser aceita + resultado certo, mas código feio/lento/gasta memória = **Pragmática**.
3. **AST Precedência (Aula 2):** precedência = profundidade. Em `2 + 3 * 4`, `*` fica mais fundo e **`+` fica na raiz** (resultado `14`).
4. **Closure em laço Python (Aula 3):** `[lambda: i for i in range(3)]` → todas devolvem **`[2, 2, 2]`** (late binding).
5. **TCO em Python (Aula 4):** CPython **não** tem TCO! Mesmo em recursão de cauda, 10.000 chamadas dão `RecursionError` (limite padrão ~1000).
6. **Tipos Algébricos (Aula 5):** `"E"` multiplica (Produto), `"OU"` soma (Soma). **Estados inválidos irrepresentáveis** = o campo nem existe na classe onde não faz sentido.
7. **Escopo estático vs. dinâmico (Aula 6):** estático/léxico usa o `ambiente` de **onde a função foi definida** (guardado na closure).
8. **Aliasing & GC (Aula 7):** `[[0]*3]*3` compartilha a mesma sublista nas 3 linhas! E contagem de referências **não coleta ciclos** — só **tracing GC** coleta ciclos.
9. **Prolog `=` vs. `is` (Aula 12):** `3 = 1 + 2` é **`false`** (`=` só unifica forma/árvore, não calcula!). E execução = cima→baixo, esquerda→direita, DFS com backtracking.
10. **Concorrência (Aulas 14–15):**
    - Paralelismo real $\le \min(\text{GOMAXPROCS}, \text{CPUs})$.
    - *Check-then-act* precisa ser **atômico**.
    - STM `atomically`: tudo ou nada, rollback/retry, **sem E/S**.
    - Em Go, enviar `slice` no canal **compartilha memória** (*isolamento é disciplina!*).
    - Supervisores Elixir/Erlang: `:one_for_one` (só o que caiu), `:rest_for_one` (o que caiu + os iniciados depois), `:one_for_all` (**todos**).

---

## Minhas Dúvidas e Erros da Sessão
*(Vamos preencher aqui conforme você for estudando e respondendo às questões!)*

- *(Ainda sem dúvidas registradas — bora começar!)*
