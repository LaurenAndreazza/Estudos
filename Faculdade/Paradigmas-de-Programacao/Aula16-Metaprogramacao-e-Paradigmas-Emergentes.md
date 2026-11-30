# Aula 16 — Metaprogramação e Paradigmas Emergentes *(Bônus — fora do escopo listado na Lista G2)*

> **Nota:** a Lista de Exercícios G2 especifica Aulas 1–8 e 12–15, mas deixamos este resumo pronto caso caia alguma questão bônus ou para seus estudos futuros!

## O que foi ensinado

### 1. Metaprogramação, Reflexão, Homoiconicidade e Macros
- **Metaprogramação:** programas que leem, geram ou transformam outros programas (fábrica de moldes).
  - *Antes de rodar (expansão/compilação):* macros em Racket, `#define` em C, templates C++.
  - *Em runtime:* reflexão (**introspecção** = olhar com `type`/`vars`/`getattr`; **intercessão** = mudar com `setattr`), decoradores `@dec`, `eval`.
- **Homoiconicidade:** código e dados têm a mesma representação (Racket/Lisp/Prolog). `quote` (`'`) congela código como dado; `eval` descongela; quasiquote (`` ` ``) + unquote (`,`) criam moldes com lacunas.
- **Função × Macro:**
  - **Função:** recebe *valores* e devolve *valor* (avalia argumentos antes).
  - **Macro:** recebe *código* e devolve *código* (antes da execução — permite curto-circuito e novas estruturas de controle).
- **Higiene:** macros em Racket respeitam escopo léxico (variável interna `tmp` não colide com `tmp` do usuário); `#define` em C é cópia textual cega (`QUADRADO(1+2)` vira `1+2*1+2 = 5`).
- **DSLs:** *externa* (sintaxe livre, exige parser próprio: SQL, Regex) vs. *interna* (usa parser/ferramentas da hospedeira).

### 2. Quatro Paradigmas Emergentes + LLMs
1. **Reativo:** valores como relações que se atualizam sozinhas quando dependências mudam (analogia: *planilha*, padrão Observador, *Streams*).
2. **Orientado a Arrays (NumPy/APL/Julia):** opera a coleção inteira sem laço (máscaras booleanas `notas[notas >= 6]` e **broadcasting**: dimensões iguais ou uma igual a 1). Muito mais rápido porque o laço roda em C compilado.
3. **Probabilístico:** incerteza e simulação (**Monte Carlo**). **Condicionar = filtrar** simulações compatíveis com o observado. (Erro cai com $1/\sqrt{N}$: 10× menos erro exige 100× mais amostras.)
4. **Diferenciável (JAX):** **diferenciação automática exata** (`jax.grad`, não aproximação numérica!) via representação intermediária `jaxpr` + transformações de programa (`grad`, `jit`, `vmap` — metaprogramação pura!).
5. **Programação com LLMs:** fluxo responsável = Especificar (com casos de borda) → Gerar → **Testar rodando** → **Ler e entender cada linha** → Ajustar. *"Quem programa continua sendo o autor responsável pelo código."*

---

## O que você precisa saber (regras de bolso)
- *"Introspecção = olhar; Intercessão = mudar."*
- *"Função: valores → valor. Macro: código → código."*
- *"Broadcasting: dimensões iguais, ou uma igual a 1."*
- *"Condicionar = filtrar (probabilístico)."*
- *"`grad`, `jit` e `vmap` recebem um programa e devolvem outro programa."*
