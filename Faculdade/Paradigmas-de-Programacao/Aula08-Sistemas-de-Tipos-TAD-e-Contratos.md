# Aula 08 — Sistemas de Tipos, Abstração de Dados (TAD) e Contratos

> *(Inclui o conteúdo visual de `The_Anatomy_of_a_Promise.pdf` — "A Anatomia de uma Promessa")*

## O que foi ensinado

### 1. Um Tipo é uma Promessa Verificável
- O poder de um tipo está no que ele **proíbe** (torna estados inválidos irrepresentáveis).
- **Dois eixos ORTOGONAIS (independentes!):**
  - **Estática × Dinâmica (MOMENTO):** Estática verifica *antes* de rodar; Dinâmica verifica *durante* a execução.
  - **Forte × Fraca (COERÇÃO implícita):** Forte recusa conversão implícita (`1 + "2"` → erro); Fraca coage para tentar continuar (`1 + "2" → "12"` em JS).
  - **Mapa rápido:** **Haskell** (estática + forte) | **Python** (dinâmica + forte + gradual) | **C** (estática + fraca com casts) | **JavaScript** (dinâmica + fraca) | **TypeScript** (estática + estrutural + gradual).

### 2. Verificação, Inferência e Segurança de Tipos
- **Inferência (Hindley-Milner):** coleta restrições na AST e aplica **Unificação** para encontrar o **tipo mais geral** (ex.: `aplicaDuas f x = f (f x)` → `(b -> b) -> b -> b`). Exige **occurs check** para barrar tipos infinitos (`a ~ a -> b`).
- **Tipagem Gradual:**
  - Em Python, `type hints` (`def f(x: int) -> int`) **NÃO verificam nada em runtime** — só o `mypy` verifica antes de rodar!
  - Em TypeScript, **`any`** desliga a verificação e contamina tudo; prefira **`unknown`** (obriga estreitar o tipo antes de usar).
- **Segurança de tipos:** **Progresso** (programa bem tipado nunca trava) + **Preservação** (executar um passo mantém o mesmo tipo).

### 3. As 4 Faces do Polimorfismo e Variância
| Face | Ideia | Exemplo |
| :--- | :--- | :--- |
| **1. Paramétrico** | Um código, muitos tipos (não olha o elemento) | `length :: [a] -> Int`, Generics Java, `TypeVar` Python |
| **2. Ad hoc** | Um nome, muitos códigos (escolhido na compilação) | Sobrecarga, Type Classes (`show` em Haskell) |
| **3. De subtipo** | Um supertipo, muitos subtipos (despacho dinâmico) | `Gato` onde se espera `Animal` |
| **4. Estrutural** | Quem tem a forma (campos/métodos), serve | TypeScript, Go (*duck typing* estático) |

- **Parametricidade ("teorema de graça"):** quanto menos o tipo permite olhar, mais o compilador prova (`a -> a` que termine só pode ser a identidade).
- **Variância:**
  - **Covariante (saída / só leitura):** `Iterable<+A>` (devolver `Gato` substitui devolver `Animal`).
  - **Contravariante (entrada):** `Callback<-A>` (aceitar `Animal` substitui exigir `Gato`).
  - **Invariante (leitura + escrita):** `List<Gato>` **NÃO** é `List<Animal>` — **mutabilidade força invariância** (senão alguém inseria um `Cão`!).

### 4. TAD, Ocultação de Informação e Contratos (Design by Contract)
- **TAD (3 camadas):** Assinatura (menu) + Axiomas (garantias invioláveis) + Implementação (cozinha escondida).
- **3 níveis de ocultação:** Classe/Python (convenção / *name mangling*, fraca) → Closure (escopo) → Módulo/Haskell (compilador, mais forte).
- **TAD vs. Objetos:**
  - **TAD:** fácil adicionar **nova operação**; difícil adicionar nova implementação.
  - **OO:** fácil adicionar **nova implementação** (nova classe); difícil adicionar nova operação (toca todas as classes).
- **Contratos (atribuição objetiva de culpa):**
  - **Pré-condição:** obrigação de **quem chama** → falhou? **Bug de quem chamou!**
  - **Pós-condição:** obrigação de **quem implementa** → falhou? **Bug de quem implementou!**
  - **Invariante:** verdade **antes e depois** de todo método público → falhou? Representação interna corrompida!

---

## O que você precisa saber para a prova

### Frases-mantra do professor
- *"Tipo, TAD e Contrato são a mesma ideia em três prazos: compilação, arquitetura e runtime."*
- *"PRÉ: obrigação de QUEM CHAMA. PÓS: obrigação de QUEM IMPLEMENTA."*
- *"Tipos provam ausência de certas falhas, nunca presença de correção."*

### As 4 Ilusões Clássicas (todas caem em prova!)
1. *"Tipagem forte = tipagem estática"* → **Falso!** Eixos ortogonais (Python é forte e dinâmica; C é estática e fraca).
2. *"Type hints do Python verificam em runtime"* → **Falso!** Python ignora em runtime; só `mypy` verifica antes.
3. *"Um tipo forte garante código correto"* → **Falso!** `reverse` tem tipo `[Int] -> [Int]` igual a `sort`.
4. *"Usar `private` cria uma abstração"* → **Falso!** `private` só esconde o nome; abstração esconde a decisão de representação.
