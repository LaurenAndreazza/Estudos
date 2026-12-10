# Trilha Anti-Vibecoding — Painel de Controle (22 Semanas)

> **Guia completo semana a semana (conceitos, aulas do CS50, laboratórios e critérios de domínio):** abra [`Roadmap-Semanal-Completo.md`](./Roadmap-Semanal-Completo.md).  
> Este arquivo funciona como o seu **painel de acompanhamento rápido**. Marque `[x]` somente quando você conseguir **explicar com suas palavras** ou **fazer sozinha sem copiar pronto**.

---

## Ciclo 0 — Pré-requisito: Perder o Medo do Terminal e do Git
- [x] Entender a diferença entre Git e GitHub
- [x] Clonar um repositório no computador (`git clone`)
- [x] Subir arquivos usando `git status`, `git add`, `git commit`, `git push`
- [x] Puxar atualizações da nuvem com `git pull`
- [x] Fazer merge de um Pull Request no GitHub
- [ ] Subir uma planilha em [`05-Planilhas-e-Arquivos/`](../05-Planilhas-e-Arquivos/README.md) pelo Git

---

## Ciclo 1 — Base de Computação & Debugging Sistemático (Semanas 1 a 5)
> Detalhes completos: [Ciclo 1 no Roadmap Semanal](./Roadmap-Semanal-Completo.md#ciclo-1--pensar-como-computador--aprender-a-debugar-semanas-1-a-5)

- [ ] **Semana 1 (`CS50x Week 0` + DevTools 101):** Binário/ASCII/RGB, algoritmos, pseudocódigo, abstração e abrir F12 (`Elements` + `Console`) no sistema rodando
- [ ] **Semana 2 (`CS50x Week 1`):** Compilação, tipos estritos, escopo de variáveis, `if/loops/funções`, *Integer Overflow*, imprecisão de ponto flutuante e CLI Linux básica
- [ ] **Semana 3 (`CS50x Week 2` — Debugging):** `debug50` (breakpoints, *Step Over/Into*), *Rubber Duck Debugging*, arrays/strings, breakpoints no DevTools e **1ª ficha** em `03-Diario-de-Bugs/`
- [ ] **Semana 4 (`CS50x Weeks 3–4`):** Busca linear vs. binária, Big-O, recursão/*Stack Overflow*, ponteiros/referências, Stack vs. Heap e por que *aliasing*/mutação quebra o React
- [ ] **Semana 5 (`CS50x Weeks 5–6`):** Stacks, Queues, Linked Lists, Trees, Hash Tables e comparação prática com Python (`try/except`, listas, dicionários)

---

## Ciclo 2 — Banco de Dados Profissional: SQL, Performance & Postgres (Semanas 6 a 9)
> Detalhes completos: [Ciclo 2 no Roadmap Semanal](./Roadmap-Semanal-Completo.md#ciclo-2--banco-de-dados-de-verdade-sql-modelagem-performance--escala-semanas-6-a-9)

- [ ] **Semana 6 (`CS50x Week 7` + `CS50 SQL Weeks 0–1`):** `SELECT`, `WHERE`, `IS NULL`, `GROUP BY`, `HAVING`, relacionamentos 1:1 / 1:N / N:N, PK/FK e `INNER`/`LEFT JOIN`
- [ ] **Semana 7 (`CS50 SQL Weeks 2–4` + Alura Postgres DML/DDL):** Normalização, `CREATE`/`ALTER TABLE`, *constraints* (`NOT NULL`, `UNIQUE`, `CHECK`), `INSERT/UPDATE/DELETE`, *Soft Delete*, `VIEW`s e ler *migrations* reais
- [ ] **Semana 8 (`CS50 SQL Week 5` + Alura Postgres Admin — fatiado):** `CREATE INDEX`, `EXPLAIN QUERY PLAN`, B-Trees, `VACUUM`/`ANALYZE`, transações **ACID** (`BEGIN/COMMIT/ROLLBACK`), *locks* e *race conditions*
- [ ] **Semana 9 (`CS50 SQL Week 6` + Alura Postgres Replicação/Segurança — fatiado):** PostgreSQL, escala vertical vs. *Read Replicas*, `GRANT`/`REVOKE`, *SQL Injection* (*Prepared Statements*) e limites reais do **RLS**

---

## Ciclo 3 — Web Moderna, JS/TS, React & Debugging Real (Semanas 10 a 14)
> Detalhes completos: [Ciclo 3 no Roadmap Semanal](./Roadmap-Semanal-Completo.md#ciclo-3--web-moderna-javascript-typescript-e-react-no-código-real-semanas-10-a-14)

- [ ] **Semana 10 (`CS50x Week 8` + Alura HTTP + Network F12):** HTTP (`GET`/`POST`), headers/payload/response, Status Codes (`200`, `301`, `400`, `401`, `403`, `404`, `500`), `curl`, HTML/CSS/DOM e raio-X de 3 ações reais no Network
- [ ] **Semana 11 (Alura JS Métodos de Array & Promises + `CS50W Week 5` apoio):** `const`/`let`, arrow functions `() => {}`, desestruturação, `{ ...spread }`, `.map`/`.filter`/`.find`, closures, Event Loop, `Promise`, `async`/`await` e `try`/`catch`
- [ ] **Semana 12 (Alura React + TypeScript + `CS50W Week 6` apoio):** SPA, `type`/`interface`, ler erros do `tsc` sem apelar para `any`, JSX, componentes, `props`, `useState` e listas com `key`
- [ ] **Semana 13 (Alura `useEffect` + React Router + React Query — Stack `Prepara_System`):** `useEffect` (dependências sem loop), `react-router-dom` (rotas protegidas e dinâmicas), Context e **TanStack Query** (`queryKey`, `useQuery`, `useMutation`, `invalidateQueries`)
- [ ] **Semana 14 (`CS50x Week 9` + `CS50W Week 7` + Alura Testes React + Vitest):** Modelo mental de Backend/API, rodar `npm test` (Vitest) + metodologia 3A/Testing Library, introdução a CI/CD & Docker e fechar **5 bugs reais investigados** em `03-Diario-de-Bugs/`

---

## Ciclo 4 — Segurança de Aplicações & FinOps na AWS (Semanas 15 a 16)
> Detalhes completos: [Ciclo 4 no Roadmap Semanal](./Roadmap-Semanal-Completo.md#ciclo-4--segurança-de-aplicações--finops-na-aws-semanas-15-a-16)

- [ ] **Semana 15 (`CS50 Cybersecurity Weeks 0–3` + `CS50W Week 8`):** AuthN vs. AuthZ, MFA, *hashing + salting*, TLS/HTTPS em trânsito vs. repouso, OWASP (XSS, CSRF, SQLi), validação client vs. server e *Threat Model* simples de dados sensíveis
- [ ] **Semana 16 (Alura AWS Custos + Solution Architect Pt.1 IAM fatiado — *antes de ligar qualquer máquina!*):**
  - [ ] **IAM (Identidade e Permissões):** ativar MFA no *root*, criar usuário admin com MFA, nunca usar *root* no dia a dia e aplicar menor privilégio
  - [ ] Configurar **AWS Budgets** e alertas de faturamento por e-mail/SMS (ex.: avisar se passar de US\$ 1, US\$ 5 ou US\$ 10)
  - [ ] Entender o **AWS Free Tier** (12 meses vs. sempre grátis vs. o que cobra desde o minuto 1)
  - [ ] Usar o **AWS Pricing Calculator** e o **Cost Explorer** para estimar custos antes de subir infraestrutura
  - [ ] Conhecer os 5 maiores "ralos" de dinheiro na AWS: **EC2/RDS ligados 24/7**, **NAT Gateway**, **Data Transfer Out**, **IPs públicos/Elásticos ociosos** e **volumes EBS/snapshots esquecidos**
  - [ ] Comparar custo real de **AWS (EC2 + RDS + VPC)** vs. plataformas gerenciadas (Supabase/Vercel) conforme o número de usuários cresce

---

## Ciclo 5 — Infraestrutura AWS na Prática: Redes, VMs, RDS & Migração (Semanas 17 a 20)
> Detalhes completos: [Ciclo 5 no Roadmap Semanal](./Roadmap-Semanal-Completo.md#ciclo-5--infraestrutura-aws-na-prática-redes-vms-rds--migração-segura-semanas-17-a-20)

- [ ] **Semana 17 (Alura Amazon VPC + Redes):** conectar CIDR/rotas de Redes com **VPC**, isolar banco em **subnet privada** (sem acesso direto da internet) e configurar **Security Groups** e NACLs liberando porta apenas para a API/backend
- [ ] **Semana 18 (Alura Linux + Amazon EC2):** criar VM Linux, acessar via **SSH** (ou SSM), atualizar SO, usar `tail -f`/`htop`/`df -h`/`ss -tulpn`, configurar firewall + `systemd` + HTTPS e desligar/terminar limpo sem sobras
- [ ] **Semana 19 (Alura RDS fatiado sem DynamoDB + Postgres Backup):** provisionar RDS na subnet privada, testar bloqueio externo de firewall, backups automáticos, *Point-in-Time Recovery* (PITR), criptografia em repouso (**KMS**) e em trânsito (**SSL/TLS**)
- [ ] **Semana 20 (Alura CloudWatch + Migração Supabase → AWS):** acompanhar logs e métricas (CPU/memória/disco/conexões) com alarmes no **CloudWatch** e desenhar o **Plano de Migração v1** com defesa em profundidade (Firewall/VPC + Backend/API + RLS) e rollback seguro (`pg_dump` / migrações)

---

## Ciclo 6 — Engenharia de IA Aplicada: RAG, GraphRAG & MCP (Semanas 21 a 22)
> Detalhes completos: [Ciclo 6 no Roadmap Semanal](./Roadmap-Semanal-Completo.md#ciclo-6--engenharia-de-ia-aplicada-rag-graphrag--mcp-semanas-21-a-22)

- [ ] **Semana 21 (Alura Flash Skills RAG + GraphRAG com Grafos):** entender embeddings, *chunking* e busca vetorial (**RAG**) vs. entidades, relações e bancos de grafos (**GraphRAG**), sabendo escolher quando cada um faz sentido (e quando GraphRAG é exagero)
- [ ] **Semana 22 (Alura MCP Servers/Tools + Arquitetura Combinada):** dominar o **Model Context Protocol (MCP)** (`Tools`, `Resources`, `Prompts`), a diferença entre memória (**RAG/GraphRAG**) e protocolo/ferramentas (**MCP**), e desenhar os 3 trabalhando juntos com segurança atrás de permissões no Assistente IA
