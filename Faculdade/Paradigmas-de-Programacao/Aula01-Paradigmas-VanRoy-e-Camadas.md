# Aula 01 — O que é um Paradigma? Taxonomia de Van Roy · Sintaxe, Semântica e Pragmática

## O que foi ensinado

### 1. Quatro níveis que muita gente confunde
- **Paradigma:** conjunto de conceitos que estrutura como você escreve, lê e raciocina sobre programas (estado, funções, objetos, relações). Ex.: funcional.
- **Linguagem:** realização concreta com sintaxe própria que suporta um ou mais paradigmas. Ex.: Haskell, Python, Java.
- **Estilo:** convenção de escrita dentro da linguagem. Ex.: PEP 8, naming.
- **Arquitetura:** organização do sistema em módulos e camadas. Ex.: hexagonal, microsserviços.

> Linguagens modernas são **multiparadigma** por pressão dos problemas reais (ex.: concorrência e dados exigiram imutabilidade).

### 2. Mesmo problema em 4 estilos (somar quadrados dos pares)
- **Imperativo:** laço + acumulador (`total = total + x * x`). Descreve *como* passo a passo — **100.000 mutações**.
- **Funcional:** `filter`/`map`/`reduce` ou `sum(x*x for x in nums if x % 2 == 0)`. Descreve *o quê* — **0 mutações**.
- **Orientado a Objetos (OO):** classe com `self._total` e método `oferecer(x)` — **100.000 mutações** (o estado foi encapsulado, não desapareceu!).
- **Declarativo / Arrays (NumPy):** `(arr[arr % 2 == 0] ** 2).sum()` — **0 mutações** no seu código Python (laço vetorizado em C por baixo).

### 3. Taxonomia de Peter Van Roy
Parte do **núcleo declarativo** (sem estado observável, sem concorrência, com transparência referencial) e vai acrescentando conceitos em **dois eixos**:
1. **Estado observável (0→3):** `0` nenhum (puro) → `1` encapsulado → `2` explícito local → `3` explícito global/compartilhado.
2. **Concorrência (0→3):** `0` ausente → `1` declarativa (determinística) → `2` troca de mensagens (Elixir/Go) → `3` memória compartilhada (threads + locks: Java/C++).

**Dois ramos do núcleo declarativo:**
- **Funcional:** unidade = função; 1 direção (entrada → saída); determinístico.
- **Lógico:** unidade = relação; unificação e busca; múltiplas direções; não determinismo é recurso central.

**Trade-off do estado explícito:**
- **Ganha:** poder de expressão, modelagem de entidades que mudam no tempo, estruturas *in place*, E/S.
- **Perde:** garantias como **transparência referencial**, **reprodutibilidade**, **raciocínio local** e paralelização sem sincronização.

### 4. As 3 Camadas de uma Linguagem
| Camada | Pergunta | Quem verifica | Quando | Exemplo de erro |
| :--- | :--- | :--- | :--- | :--- |
| **Sintaxe** | A forma está válida? | Parser / Compilador | Antes de rodar | `if x > 0` sem `:` |
| **Semântica** | O significado/resultado está certo? | Testes, provas, revisão | Durante/depois | `sum(xs) / len(xs) + 1` (fórmula errada) |
| **Pragmática** | O uso/legibilidade/recurso está bom? | Revisão humana, linters | Longo prazo | `l = [x for x in range(10**8)]` (nome opaco, desperdiça memória) |

---

## O que você precisa saber para a prova

### Frases-mantra do professor
- *"Regra de Van Roy: acrescente o conceito mais fraco que resolve o seu problema, e nenhum além dele."*
- *"Menos conceitos = mais garantias. Mais conceitos = mais poder."*
- *"O paradigma é escolha do programa que você escreve, não do logotipo da linguagem."*
- *"O compilador só protege você da primeira camada (sintaxe)."*

### Pegadinhas clássicas
1. **Acrescentar estado/exceções/threads ao núcleo de Van Roy:** **ganha** poder de expressão e **perde** garantias (reprodutibilidade, raciocínio local).
2. **Parser aceita + resultado está certo, mas colega recusa na revisão** (nome ruim / gasta memória demais) → problema de **Pragmática** (não sintaxe nem semântica!).
3. *"Funcional é só usar map e filter"* → **Falso** (funcional é ausência de estado observável).
4. *"OO é herança e classes"* → **Falso** (Alan Kay definiu OO por troca de mensagens).
5. *"Declarativo é mais lento"* → **Falso** (SQL e NumPy batem laços manuais).
