# Resumo Completo — Prova G2 de Redes de Computadores (Prof. Elgio Schlemer)

> **Fontes analisadas:** Aulas 11 a 16 (slides completos) + Exercícios EX9, EX10, EX12 e EX13 (63 questões reais da G2).  
> **Modo de estudo:** **SEM COLA na prova** → foco em macetes rápidos e entendimento direto.

---

## Bloco 1 — Roteamento IPv4, Sub-redes (CIDR), VLANs e DHCP (EX13 Q1–Q6)
- **Longest Prefix Match:** roteador escolhe sempre a rota com a **maior máscara** (mais específica).
- **Rota Padrão (`0.0.0.0/0`):** usada quando o destino não bate com nenhuma outra rota.
- **TTL no IPv4:** decrementado a cada salto; ao chegar a **0**, o pacote é descartado (impede loops infinitos!). *(Atenção: TTL no **DNS** é tempo de **cache**!)*
- **Sub-rede rápida (`/24` → 4 sub-redes):** precisa de 2 bits ($2^2 = 4$) → `/24 + 2 = /26` (`255.255.255.192`), 64 IPs por rede (**62 hosts úteis**, tira rede e broadcast), redes: `.0/26`, `.64/26`, `.128/26`, `.192/26`.
- **Inconsistência de máscara (AND binário):** Máquina B (`.200/25`, rede `.128/25`) faz AND com Máquina A (`.10` → cai na `.0/25`). Acha que está em rede remota e manda para o **default gateway**!
- **VLANs e IEEE 802.1Q:**
  - Cada VLAN = **1 domínio de broadcast isolado** (sem roteador, broadcast `FF:FF:FF:FF:FF:FF` não passa para outra VLAN!).
  - Porta **trunk** 802.1Q insere **tag de 4 bytes**, **EtherType `0x8100`** e **VLAN ID (VID) de 12 bits**.
- **DHCP Discover:** origem **`0.0.0.0`**, destino **`255.255.255.255`**, MAC destino **`FF:FF:FF:FF:FF:FF`**.

---

## Bloco 2 — Transporte (UDP vs. TCP), Concorrência de Servidor e NAT/CGNAT (Aulas 11–12 + EX9/EX10)
- **UDP:** sem confiabilidade nem ordem nativa; cabeçalho simples (Porta Origem, Porta Destino, Tamanho, Checksum). Confiabilidade/concorrência ficam por conta da **aplicação**.
- **TCP:** confiável e ordenado. **Handshake 3 vias:** `SYN → SYN+ACK → ACK`. Servidor = modo **PASSIVO**; Cliente = modo **ATIVO**. **Janela deslizante** = tamanho do buffer (`Janela = 0 → PAUSE`).
- **Servidor TCP sem concorrência (`bind` → `listen` → `accept`):** novos clientes aguardam numa **fila de espera** gerenciada pela pilha TCP do SO até o servidor voltar ao `accept`.
- **Técnicas de concorrência TCP:**
  - **Concorrência simples (`fork` pós-`accept`):** **sem limite pré-estabelecido de clientes**, mas **peca no desempenho** (cria e mata processo a cada cliente).
  - **Estouro da manada:** cria $N$ filhos antes do `accept` → **limita** o número de clientes a $N$.
  - **Melhor desempenho:** gerenciamento de **Threads** pré-criadas acordadas pelo pai.
- **NAT Dinâmico (PAT / 1:N):** 1 IP público para vários privados; cliente sai em porta alta (ex.: 2000), NAT abre porta no IP público (tenta usar a 2000 se livre), associa na tabela e traduz IP + porta de origem.
- **CGNAT (Carrier-Grade NAT):** NAT 1:N feito pelo **provedor** compartilhando IP público entre muitos clientes (**duplo NAT**, faixa **`100.64.0.0/10`** — RFC 6598). Impacto: **limite de portas públicas por usuário**, prejudicando P2P e jogos online.

---

## Bloco 3 — IPv6 e Transição IPv6 ↔ IPv4 (Aulas 13–14 + EX9/EX10)
- **Tamanho e notação:** **128 bits** (resolve esgotamento do IPv4), **hexadecimal em blocos de 16 bits**, **`::`** abrevia um ou mais grupos de zeros.
- **Cabeçalho IPv6:** tamanho **FIXO (10 words / 40 bytes)** e **8 campos** (mais leve para roteadores!). **SEM checksum** e **SEM fragmentação em roteadores** (fragmentação só na origem!). Suporte nativo a **QoS** (Prioridade + Rótulo de fluxo).
- **Comunicação:** **Unicast** (1 destino), **Anycast** (nó mais próximo de um conjunto), **Multicast** (grupo). **NÃO existe broadcast** (emulado por multicast).
- **Endereços-chave:**
  - Localhost: **`::1/128`**
  - **Link-local (`FE80::/64`):** válido apenas na rede local, **não roteável**!
  - **Global Unicast (`2000::/3`):** **Prefixo de Roteamento Global (RIR/ISP) + ID da Sub-rede (cliente) + IID (64 bits)**.
  - **EUI-64 (MAC no IID):** **caiu em desuso** por expor o hardware/MAC e comprometer a **privacidade** (rastreamento entre redes) → substituído por IID aleatório/temporário.
- **Atribuição automática:** **SLAAC** (sem servidor, *stateless* via NDP/ICMPv6) vs. **DHCPv6** (depende de servidor).
- **Transição:**
  - **NAT64 (RFC 6146):** traduz **IPv6 → IPv4** usando prefixo especial (`64:ff9b::/96`) para dispositivos IPv6 falarem com IPv4 (desvantagem: complexidade).
  - **DNS64 (RFC 6147):** se não há `AAAA`, sintetiza a partir do `A` com o prefixo do NAT64.
  - **SIIT:** tradução *stateless* **1 IPv4 ↔ 1 IPv6** (sem configuração adicional no dispositivo).

---

## Bloco 4 — DNS, HTTP (Virtual Host) e QUIC / HTTP 3.0 (Aulas 15–16 + EX12/EX13)
- **Portas:** `22` SSH | `25` SMTP | `53` DNS | `80` HTTP | `443` HTTPS.
- **Registros DNS (decore os 5!):**
  - **`A`** → domínio → **IPv4**
  - **`AAAA`** → domínio → **IPv6**
  - **`MX`** → servidor de **e-mails** (retorna **nome de máquina** → precisa de **2ª consulta** para pegar o IP!)
  - **`NS`** → servidores DNS responsáveis pela **zona de domínio**
  - **`CNAME`** → **alias** (nome → outro nome)
  - **TTL no DNS:** tempo que o registro fica em **cache**.
- **Servidores & Consultas:**
  - **Root:** conhece os servidores de nível superior (TLD).
  - **Master vs. Slave:** Master tem os dados primários; Slaves replicam do Master.
  - **Recursiva:** o servidor DNS busca e devolve a **resposta completa**.
  - **Iterativa:** o servidor devolve o endereço do **próximo servidor DNS** a consultar.
- **Virtual Host (HTTP 1.1 — cabeçalho `HOST:`):** permite que **1 único IP atenda múltiplos domínios HTTP**.
  - *Questão clássica:* gerenciar **10 domínios com 10 sites HTTP** → **bastam 2 IPs públicos** (os 2 DNS, Master e Slave), e um deles ainda faz HTTP com **Virtual Host**!
- **HTTP 3.0 & QUIC (RFC 9000):** roda sobre **UDP** (não TCP!), **TLS obrigatório**, handshake rápido e **ID de conexão** (trocar de Wi-Fi para 4G/5G muda o IP, mas a conexão **não cai**!).
