# Aula 14 — Concorrência I: Memória Compartilhada, Corridas, Deadlocks (Go) e STM (Haskell)

## O que foi ensinado

### 1. Concorrência × Paralelismo
- **Concorrência:** lidar com várias tarefas ao mesmo tempo (intercaladas, mesmo em 1 único núcleo).
- **Paralelismo:** executar várias tarefas **literalmente no mesmo instante** (exige mais de 1 núcleo físico).
- **Fórmula da aula:**
  $$\text{Paralelismo real} \;\le\; \min(\text{GOMAXPROCS},\; \text{número de CPUs})$$
  Exemplo: `CPUs: 2` e `GOMAXPROCS: 4` → no máximo **2 goroutines** executam no mesmo instante!

### 2. Condições de Corrida (*Race Conditions*) e Sincronização
- **Lost Update:** duas goroutines leem `contador = 5` e ambas escrevem `6` (uma soma some).
- **Verificar e Agir (*Check-then-act*):**
  ```go
  if saldo >= valor { // 1. verifica
      runtime.Gosched()
      saldo -= valor  // 2. age
  }
  ```
  Duas goroutines chamando `sacar(80)` com `saldo = 100` passam ambas pelo `if` → saldo final **`-60`**!  
  **Regra violada:** **verificar e agir precisam ser uma operação só (atômica)** (protegidas pelo mesmo `sync.Mutex`).
- **`sync.Mutex`:** `mu.Lock()` / `defer mu.Unlock()` cria uma **seção crítica**.
- **`sync/atomic`:** bom para um único contador (`contador.Add(1)`), mas **não** resolve invariantes entre múltiplas variáveis (e fazer `Load()` + `Store(v+1)` continua com corrida!).
- **Passar `WaitGroup`/`Mutex` em Go:** **sempre por ponteiro** (`*sync.WaitGroup`, `&wg`) — passar por valor copia o lock e trava o programa!

### 3. Deadlock e as 4 Condições de Coffman
Em Go: `fatal error: all goroutines are asleep - deadlock!` (mata o processo inteiro).
**As 4 condições de Coffman** (todas precisam ocorrer juntas):
1. Exclusão mútua | 2. Posse e espera | 3. Sem preempção | 4. **Espera circular**.
- **Solução clássica:** **ordem global de locks** (todas as goroutines travam os recursos na mesma ordem, ex.: menor `id` primeiro — quebra a espera circular!).
- **Deadlock em canal sem buffer:** `ch := make(chan int); ch <- 42` na mesma goroutine bloqueia para sempre (ninguém está lendo!).

### 4. Memória Transacional por Software — STM (Haskell)
- Usa `TVar` (`readTVar`, `writeTVar`, `modifyTVar'`, `check`) dentro de **`atomically`**.
- **O que `atomically` garante:** a transação acontece **por inteiro ou não acontece (tudo ou nada)**; se houver conflito com outra thread, ela é **desfeita (rollback) e reexecutada automaticamente**.
- **Proibido dentro de `atomically`:** operações de **E/S** (imprimir na tela, enviar rede — pois podem repetir no rollback!).
- **Bloqueio em `check`/`retry` (STM) ≠ Deadlock de Coffman:** não há ciclo nem posse-e-espera.

---

## O que você precisa saber para a prova

### Frases-mantra do professor
- *"Paralelismo real ≤ menor valor entre GOMAXPROCS e o número de núcleos."*
- *"Verificar e agir precisam ser uma operação só (atômica)."*
- *"Remover `Gosched()` não corrige a corrida — só esconde."*
- *"Regra contra deadlock de Mutex: todas as goroutines pegam os locks na mesma ordem."*

### Pegadinhas clássicas
1. **`CPUs: 2`, `GOMAXPROCS: 4`:** quantas executam de fato no mesmo instante? **`2`** (nunca passa das CPUs físicas!).
2. **Saque duplo resultando em `-60`:** regra violada = **verificar e agir precisam ser atômicos**.
3. **STM `atomically`:** **NÃO** permite E/S, **NÃO** é um Mutex global — garante **tudo ou nada** com **rollback e reexecução em conflito**.
