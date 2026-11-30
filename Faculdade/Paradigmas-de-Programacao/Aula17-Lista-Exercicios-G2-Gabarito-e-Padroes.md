# Aula 17 — Análise da Lista de Exercícios G2 (30 Questões + Padrões do Professor)

> **Formato oficial da Prova G2:** 30 questões de múltipla escolha — **Contexto + Pergunta + 4 alternativas (A, B, C, D)**, apenas 1 correta.  
> **Escopo oficial da Prova G2:** **Aulas 1 a 8 e Aulas 12 a 15** *(A Aula 16 — Metaprogramação/Macros/NumPy/JAX — está resumida na pasta como bônus, mas a lista oficial da G2 cobra especificamente Aulas 1–8 e 12–15!).*

---

## Raio-X do Estilo do Professor (e Padrões de Materiais Feitos com IA/Claude)

Observando a lista e os materiais da disciplina (Prof. Cassiano Moralles), existem **4 padrões fortíssimos** que vão te dar vantagem na hora da prova:

1. **O enunciado quase sempre entrega a "frase-mantra" da aula:**
   - *"precedência = profundidade"* (Aula 2)
   - *"E multiplica, OU soma"* / *"estado inválido não é representável"* (Aula 5)
   - *"filter é o inspetor"* (Aula 4)
   - *"Verificar e agir precisam ser uma operação só (atômica)"* (Aula 14)
   - *"Em Go, isolamento é disciplina"* (Aula 15)
   - *"PRÉ: obrigação de QUEM CHAMA"* (Aula 8)
2. **Padrão clássico de alternativas estilo Claude:**
   - A alternativa **correta** frequentemente é a **mais precisa e didática**, trazendo o **porquê** logo depois de dois pontos (`:`) ou vírgula (ex.: *"Porque o campo nota só existe no construtor Entregue: o estado inválido não é representável"*, *"main vê: [99 2 3], porque o slice enviado aponta para o mesmo array: em Go, isolamento é disciplina"*).
   - As **erradas (distratores)** seguem 3 moldes fixos:
     1. **Absurdo absoluto** (fácil de eliminar): *"Python proíbe..."*, *"nenhuma, porque Python não permite recursão"*, *"A, B e C nunca..."*.
     2. **Intuição falsa de iniciante** (a pegadinha principal!): achar que `[lambda: i for i in range(3)]` dá `[0, 1, 2]` (dá `[2, 2, 2]`), achar que `[[0]*3]*3` altera só 1 linha (altera as 3!), achar que `3 = 1 + 2` em Prolog é `true` (é `false`, pois `=` unifica forma, não calcula!).
     3. **Inversão de pares conceituais**: escopo estático vs. dinâmico (`11` vs. `101`), pré-condição vs. pós-condição, contagem de referências vs. tracing GC, `:one_for_one` vs. `:rest_for_one` vs. `:one_for_all`.
3. **Questões de "execute mentalmente o código" são curtas e previsíveis:** sempre testam **uma única pegadinha famosa** daquela aula (não há contas longas).
4. **Atenção à Aula 2 (Gramáticas / EBNF / Precedência):** ela aparece nos Exercícios 3 e 4 da lista mesmo não havendo um PDF separado de Aula 2 na pasta — já incluímos tudo o que você precisa dela no resumo de revisão!

---

## Gabarito Comentado das 30 Questões da Lista G2

> **Como usar:** tente responder mentalmente antes de olhar a resposta. Se errar qualquer uma, avise no chat para anotarmos no seu arquivo de dúvidas!

| # | Aula | Tema | Gabarito | Por quê (resumo direto) |
| :-: | :-: | :--- | :-: | :--- |
| **1** | 1 | Taxonomia de Van Roy | **C** | Acrescentar estado/exceções/threads ao núcleo declarativo **ganha poder de expressão**, mas **perde garantias** (como reprodutibilidade e raciocínio local). |
| **2** | 1 | Sintaxe, Semântica e Pragmática | **D** | Sintaxe OK (parser aceita), Semântica OK (resultado certo), mas nome opaco (`l`) e memória desperdiçada (`10**8`) são problemas de **Pragmática** (qualidade/uso humano e de recursos). |
| **3** | 2 | EBNF | **B** | Em EBNF (ISO/IEC 14977): `{ }` = **zero ou mais repetições**; `[ ]` = opcional; `"..."` = terminal literal; `(* ... *)` = comentário. |
| **4** | 2 | Precedência na AST | **A** | Precedência = profundidade. `*` está mais fundo, então liga mais forte (`3 * 4 = 12`). Logo **`+` fica na raiz da AST** (executado por último) e o valor é `2 + 12 = 14`. |
| **5** | 3 | Cálculo Lambda: livres e ligadas | **B** | Em `λx.(x y)`, o `λx` liga `x` dentro do corpo (**`x` ligada**); `y` não tem `λy` envolvendo-o (**`y` livre**). |
| **6** | 3 | Beta-redução | **C** | `((λx.λy.x) a) b` → substitui `x := a` → `(λy.a) b` → substitui `y := b` (como `y` não aparece, descarta `b`) → **`a`**. |
| **7** | 3 | Captura em laço (late binding) | **D** | Em Python, as lambdas capturam a **variável `i`** (não o valor no momento). Quando o laço acaba, `i` vale `2`, então todas retornam `2` → **`[2, 2, 2]`**. |
| **8** | 4 | `filter` | **A** | `filter` mantém apenas quem retorna `True` para `x % 2 == 0` (pares), sem alterar os elementos → **`[2, 4, 6]`**. |
| **9** | 4 | Recursão de cauda | **B** | Na versão 1 ainda falta multiplicar por `n` *depois* que `fat(n-1)` volta. Na versão 2, `return fat(n - 1, n * ac)` é a **última operação**, sem nada em volta. |
| **10** | 4 | TCO em Python | **A** | **CPython não implementa TCO** (otimização de chamada de cauda): mesmo em forma de cauda, empilha 1 frame por chamada e estoura o limite padrão (~1000) gerando `RecursionError`. |
| **11** | 5 | Tipo produto | **C** | "E" multiplica: `bool` tem 2 valores → `tuple[bool, bool]` tem $2 \times 2 = \mathbf{4}$ valores. |
| **12** | 5 | Estados inválidos irrepresentáveis | **B** | `nota` só existe na classe `Entregue` (não existe em `Rascunho`). O próprio tipo impede representar o estado inválido! |
| **13** | 6 | Escopo estático (léxico) | **D** | Com escopo estático, `f` enxerga o `x = 10` de onde foi **definida** (não o `x = 100` de onde foi chamada). Logo `10 + 1 = 11`. *(Se fosse dinâmico, daria 101!)* |
| **14** | 6 | `apply` e Closure | **A** | `fun.ambiente` é o **ambiente em que a função foi definida**, guardado dentro da closure (isso que garante o escopo léxico!). |
| **15** | 7 | Aliasing em matrizes | **B** | `[[0]*3]*3` cria **3 referências para a mesma sublista**! Alterar `errada[0][0] = 1` muda todas as 3 linhas → **`[[1, 0, 0], [1, 0, 0], [1, 0, 0]]`**. |
| **16** | 7 | Coleta de lixo (ciclos) | **C** | Contagem de referências **falha em ciclos** (cada objeto tem contagem 1). Só um coletor com **rastreamento (tracing / mark-and-sweep)** a partir das raízes detecta e libera ciclos! |
| **17** | 8 | Polimorfismo | **C** | `length :: [a] -> Int` funciona para qualquer tipo `a` sem inspecionar o elemento = **Polimorfismo Paramétrico** (Generics / `TypeVar`). |
| **18** | 8 | Contratos (Pré/Pós/Invariante) | **B** | Pré-condição é **obrigação de quem chama**. Se falhou, o bug é **de quem chamou**! *(Se falhasse a pós-condição, a culpa seria de quem implementou.)* |
| **19** | 12 | Regras em Prolog | **A** | `:-` lê-se **"se"** e `,` lê-se **"e"**: *X é avô de Z **se** X é genitor de algum Y **e** Y é genitor de Z*. |
| **20** | 12 | Os "iguais" do Prolog (`=` vs `is`) | **D** | Em Prolog, `=` faz **unificação estrutural**, não conta aritmética! `1 + 2` é a árvore `+(1, 2)`, diferente do átomo `3` → **`false`**. *(Para calcular, usa-se `3 is 1 + 2`.)* |
| **21** | 12 | Estratégia de execução do Prolog | **A** | Cláusulas **de cima para baixo**, objetivos **da esquerda para a direita**, **busca em profundidade (DFS)** com **backtracking** quando falha. |
| **22** | 13 | Backtracking | **B** | 2 entradas $\times$ 2 pratos = **4 respostas**. Como lê de cima para baixo, a primeira é **`E = salada, P = massa`**. |
| **23** | 13 | CLP(FD) | **C** | $A = 2B$ e $A + B = 36 \Rightarrow 3B = 36 \Rightarrow B = 12, A = 24$ → **`A = 24, B = 12`**. *(Pegadinha: não inverter na A!)* |
| **24** | 13 | Prolog vs CLP vs ASP | **A** | Coloração de grafos (modelos completos com regras de escolha e restrição) foi o exemplo clássico de **ASP (`clingo`)**. |
| **25** | 14 | Concorrência vs Paralelismo (Go) | **B** | Paralelismo real $\le \min(\text{GOMAXPROCS}, \text{CPUs}) = \min(4, 2) = \mathbf{2}$. |
| **26** | 14 | Condição de corrida (*check-then-act*) | **A** | Duas goroutines verificaram `saldo >= 80` antes de qualquer uma subtrair. **Verificar e agir precisam ser uma operação atômica** (ex.: protegida por Mutex). |
| **27** | 14 | Memória Transacional (STM) | **D** | `atomically` garante **atomicidade (tudo ou nada)** com **rollback e reexecução automática** em caso de conflito (e **proíbe** E/S dentro da transação!). |
| **28** | 15 | Canal com buffer em Go | **D** | Buffer de tamanho 3 já está cheio (1, 2, 3). O 4º envio (`ch <- 4`) **bloqueia (espera)** até alguém ler do canal. *(Se ninguém ler, dá deadlock!)* |
| **29** | 15 | Isolamento em Go | **C** | Em Go, enviar um `slice` pelo canal envia a referência ao mesmo array subjacente. Alterar `r[0] = 99` muda `s` → **`main vê: [99 2 3]`** (*em Go, isolamento é disciplina!*). |
| **30** | 15 | Estratégias de reinício (Elixir/Erlang) | **D** | `:one_for_all` = se **um** filho cai, **todos** (A, B e C) reiniciam juntos! *(Compare: `:one_for_one` = só B; `:rest_for_one` = B e C.)* |
