# Aula 07 — Paradigma Imperativo: Estado, Aliasing, Cópias e Gerência de Memória

## O que foi ensinado

### 1. Estado Nomeado, Atribuição Destrutiva e Quebra da Transparência
- **Variável mistura 3 coisas:** nome, endereço (célula de memória) e valor.
- **Atribuição destrutiva (`x := 8`):** reescreve a mesma célula (o valor antigo some).
- **Variável em Python é um "post-it" (etiqueta):** `b = a` cola outro post-it no **mesmo objeto**, sem copiar.
- **Quebra da transparência referencial:** com estado, a ordem de avaliação muda o resultado (`x = 1; x + (x := 10)` dá `11` da esq→dir e `20` da dir→esq).

### 2. Aliasing, Cópias e Passagem de Parâmetros
- `==` compara conteúdo; `is` compara identidade (mesmo objeto na memória / `id(a)`).
- **Armadilha clássica de matrizes em Python:**
  ```python
  errada = [[0] * 3] * 3   # 3 apelidos para a MESMA sublista!
  errada[0][0] = 1
  print(errada)            # [[1, 0, 0], [1, 0, 0], [1, 0, 0]] !!

  correta = [[0] * 3 for _ in range(3)]  # 3 listas independentes
  ```
- **3 níveis de cópia:**
  - *Apelido* (`b = a`): compartilha tudo.
  - *Cópia rasa* (`list(a)`, `a[:]`, `copy.copy`): nova lista externa, mas **elementos internos mutáveis continuam compartilhados**!
  - *Cópia profunda* (`copy.deepcopy`): duplica tudo recursivamente (isolamento total).
- **Passagem de parâmetros:**
  - *Por valor:* copia para célula nova.
  - *Por referência:* passa a mesma célula.
  - *Por compartilhamento (Python):* passa novo post-it para o mesmo objeto (`y = [9]` não afeta fora; `y.append(9)` ou `lista += [0]` **afeta fora**!).

### 3. Interpretador Etapa 2 (com Estado)
- `Ambiente` liga `nome → endereço`; `Memoria` liga `endereço → valor`.
- **3 construtores novos:**
  - `Atrib(nome, valor)`: busca o **endereço já existente** e escreve lá (não aloca célula nova!).
  - `Seq(exps)`: avalia em ordem e devolve o último resultado.
  - `Enquanto(cond, corpo)`: **reavalia `cond` a cada volta** (se avaliar só 1 vez, entra em loop infinito!).
- **Estruturas de controle:** Teorema de Böhm–Jacopini (sequência, seleção, repetição bastam) e **invariante de laço** (verdade antes e depois de cada volta).

### 4. Pilha, Heap e Gerência de Memória (Coleta de Lixo / GC)
- **Pilha (*Stack*):** quadros de função (LIFO), automática e finita (`RecursionError`).
- **Heap:** onde vivem objetos dinâmicos enquanto alcançáveis.
- **3 estratégias de liberação de memória:**
  1. **Manual (`free` em C/C++):** controle total, mas risco de vazamento ou *double free*.
  2. **Contagem de referências (CPython padrão, Swift):** imediata e sem pausas, mas **CEGA PARA CICLOS** (`A → B → A` têm contagem 1 cada e nunca chegam a zero!).
  3. **Coletor de lixo com rastreamento (*Tracing GC* / Mark-and-Sweep — Java, Go, JS, coletor geracional do CPython):** parte das **raízes**, marca tudo que é alcançável e recolhe o resto → **consegue liberar ciclos**!
- **Rust (*Ownership*):** resolve aliasing + mutação em tempo de compilação (1 dono por valor; proíbe dois empréstimos mutáveis simultâneos).

---

## O que você precisa saber para a prova

### Frases-mantra do professor
- *"Aliasing não é erro. Erro é não saber que ele existe."*
- *"Bagunça dentro da cozinha, prato limpo na mesa"* (imperativo disciplinado: mutação local invisível de fora).
- *"Ter GC não significa não vazar memória"* (cache sem limite e listeners globais continuam alcançáveis e vazam!).

### Pegadinhas clássicas
1. **`errada = [[0] * 3] * 3; errada[0][0] = 1`:** imprime **`[[1, 0, 0], [1, 0, 0], [1, 0, 0]]`**!
2. **Dois objetos em ciclo sem nenhuma variável apontando para eles:** **contagem de referências NÃO libera** — só o **Tracing GC (rastreamento a partir das raízes)** consegue liberar!
3. **`lista += [0]` vs. `lista = lista + [0]`:** `+=` muta a lista no lugar; `+` cria uma lista nova.
4. **Cópia rasa (`a[:]`):** segura só quando os elementos internos são imutáveis (ex.: `int`, `str`); em lista de listas, continua com aliasing interno!
