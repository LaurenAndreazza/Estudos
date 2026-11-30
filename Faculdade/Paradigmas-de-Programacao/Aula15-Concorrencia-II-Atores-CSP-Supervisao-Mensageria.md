# Aula 15 — Concorrência II (Atores, CSP, Supervisão) e Taxonomia de Mensageria

## O que foi ensinado

### 1. Troca de Mensagens: Atores (Elixir/Erlang) × CSP (Go)
> *"Não comunique compartilhando memória; compartilhe memória comunicando."* (Rob Pike)

| Dimensão | Atores (Elixir / Erlang) | CSP (Go) |
| :--- | :--- | :--- |
| **Endereçamento** | Envia para um **PID** (endereço do ator) | Envia para um **canal** (receptor anônimo) |
| **Envio** | **Assíncrono** (vai para a caixa de correio) | Sem buffer: **síncrono** (encontro); com buffer: bloqueia quando cheio (**backpressure**) |
| **Isolamento de estado** | **Garantido pela linguagem** (dados imutáveis, cópia) | **Por disciplina!** (ponteiros e `slice` compartilham memória!) |
| **Falhas** | Isoladas por processo (*let it crash*) | `panic` sem `recover` no `defer` da mesma goroutine **derruba tudo** |

### 2. Canais com Buffer e Isolamento em Go
- **Canal com buffer (`ch := make(chan int, 3)`):** aceita 3 envios sem ninguém lendo. No **4º envio (`ch <- 4`)**, com o buffer cheio e ninguém recebendo, **o envio bloqueia (espera)** até alguém ler! *(Não descarta, não cresce, não fecha!)*
- **Isolamento em Go é disciplina:**
  ```go
  s := []int{1, 2, 3}
  // envia s pelo canal; outra goroutine faz r[0] = 99
  fmt.Println("main vê:", s) // Imprime: main vê: [99 2 3] !!
  ```
  Por quê? Porque um `slice` enviado pelo canal aponta para o **mesmo array subjacente**! (Para isolar, precisa clonar o slice.)
- **Regra de fechamento em Go:** **fecha o canal quem envia (`close(out)`), nunca quem recebe.**
- **Timeouts:** em Go usar canal com buffer `1` no `select` + `time.After` (evita *goroutine leak*); em Elixir usar `make_ref()` + pin `^id` (**ID de correlação**) para evitar que uma resposta atrasada polua o próximo `receive`.

### 3. *Let It Crash*, Link × Monitor e Estratégias de Reinício (OTP / Elixir)
- **Erro esperado** (ex.: saldo insuficiente) → trate. **Erro inesperado** (bug/corrupção) → **deixe cair** para o Supervisor reiniciar num estado inicial limpo.
- **Link (`spawn_link`):** bidirecional, propaga falha. **Monitor (`Process.monitor`):** unidirecional, só manda mensagem `{:DOWN, ...}` sem derrubar quem monitora.
- **As 3 Estratégias de Reinício do Supervisor** (processos iniciados na ordem **A, B, C** — e **B cai**):

| Estratégia | O que reinicia quando **B** cai? |
| :--- | :--- |
| **`:one_for_one`** | **Só B** reinicia |
| **`:rest_for_one`** | **B e C** reiniciam *(quem caiu + os iniciados depois dele)* |
| **`:one_for_all`** | **A, B e C** reiniciam juntos *(TODOS!)* |

*(Limite padrão OTP: >3 reinícios em 5s → supervisor desiste e escala para cima.)*

### 4. Mensageria no Mercado (Fila × Log)
- **Fila (o broker trabalha):** mensagem = **tarefa/comando**; após `ACK`, sai da fila; falha → retry → **DLQ** (*Dead Letter Queue*). Ex.: RabbitMQ, Amazon SQS, Azure Service Bus.
- **Log distribuído (o consumidor trabalha):** mensagem = **fato/evento** retido em partições; cada grupo avança seu próprio **offset** → permite **replay**! Ex.: Apache Kafka, Redpanda, Kinesis.
- **Outras famílias:** Híbridos (Pulsar, NATS JetStream), Pub/Sub leve IoT/edge (Mosquitto, EMQX, Redis Pub/Sub), Event bus serverless (Google Pub/Sub, AWS SNS/EventBridge).

---

## O que você precisa saber para a prova

### Frases-mantra do professor
- *"Em Go, isolamento é disciplina."*
- *"Erro esperado: trate. Erro inesperado: deixe cair."*
- *"Fila: o broker trabalha (tarefa). Log: o consumidor trabalha (fato/offset/replay)."*

### Pegadinhas clássicas
1. **Canal com buffer de 3 já cheio + `ch <- 4`:** **bloqueia (espera)** até alguém receber!
2. **Slice enviado por canal em Go e alterado na outra goroutine:** imprime **`[99 2 3]`**, pois compartilha o mesmo array!
3. **Estratégias de reinício (A, B, C; B cai):** `:one_for_one` = só B | `:rest_for_one` = B e C | **`:one_for_all` = A, B e C juntos**!
