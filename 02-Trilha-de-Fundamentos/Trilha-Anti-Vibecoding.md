# Trilha Anti-Vibecoding (Do Zero ao Debugging)

Marque `[x]` somente quando você conseguir **explicar com suas palavras** ou **fazer sozinha sem copiar pronto**.

---

## Fase 0 — Perder o medo do Terminal e do Git
- [x] Entender a diferença entre Git e GitHub
- [x] Clonar um repositório no computador (`git clone`)
- [x] Subir arquivos usando `git status`, `git add`, `git commit`, `git push`
- [x] Puxar atualizações da nuvem com `git pull`
- [x] Fazer merge de um Pull Request no GitHub
- [ ] Subir uma planilha em `05-Planilhas-e-Arquivos/` pelo Git

## Fase 1 — Raio-X do Navegador (DevTools)
- [ ] Abrir o DevTools (F12) no site rodando
- [ ] Ler uma mensagem de erro vermelha na aba **Console** e achar o arquivo e a linha
- [ ] Abrir a aba **Network (Rede)** e identificar uma chamada que falhou (`400`, `401`, `403`, `404`, `500`)
- [ ] Inspecionar o que o site enviou (*Payload*) e o que o servidor respondeu (*Response*)

## Fase 2 — Ler Código JavaScript e TypeScript sem Travar
- [ ] Variáveis (`const` vs `let`), tipos básicos (string, number, boolean), objetos `{}` e listas `[]`
- [ ] Funções (normais e arrow functions `() => {}`) e parâmetros
- [ ] Condições (`if/else`, ternário `? :`, `&&`) e loops/métodos de lista (`.map`, `.filter`, `.find`)
- [ ] Código assíncrono: entender o que `async`, `await` e `Promise` fazem (por que às vezes o dado vem `undefined`!)
- [ ] TypeScript básico: ler uma mensagem de erro de tipo em vez de ignorar

## Fase 3 — Como o React Funciona no Meu Software
- [ ] O que é um Componente e o que são `props`
- [ ] O que é Estado (`useState`) e por que a tela só muda quando o estado muda
- [ ] O que faz um `useEffect` (e por que ele às vezes entra em loop ou não roda na hora certa)
- [ ] Rotas (`react-router-dom`): como um endereço URL vira uma tela
- [ ] TanStack Query: o que são `queryKey`, `useQuery`, `useMutation` e `invalidateQueries` (cache!)

## Fase 4 — Banco de Dados, Permissões e Debugging Real
- [ ] Como o Frontend conversa com o Supabase
- [ ] O que é RLS (*Row Level Security*) e por que um dado pode "sumir" mesmo existindo no banco
- [ ] Rodar testes automatizados localmente (`npm test`) e ler quando um teste falha
- [ ] Investigar e registrar pelo menos **5 bugs reais** em `03-Diario-de-Bugs/`

## Fase 5 — AWS: Infraestrutura, Banco, Segurança e Custos (Escalando o `Prepara_System`)

### 5.1 — Entender e Controlar os Custos da AWS *(começar por aqui antes de ligar qualquer máquina!)*
- [ ] Configurar **AWS Budgets** e alertas de faturamento por e-mail/SMS (ex.: avisar se passar de US\$ 5 ou US\$ 10)
- [ ] Entender o **AWS Free Tier** (o que é grátis por 12 meses, o que é sempre grátis e o que cobra desde o minuto 1)
- [ ] Usar o **AWS Pricing Calculator** e o **Cost Explorer** para estimar custos antes de subir infraestrutura
- [ ] Conhecer os 5 maiores "ralos" de dinheiro na AWS: **EC2/RDS ligados 24/7**, **NAT Gateway**, **tráfego de saída (*Data Transfer Out*)**, **IPs públicos elásticos ociosos** e **volumes EBS/snapshots esquecidos**
- [ ] Saber comparar custo real de **AWS (EC2 + RDS + VPC)** vs. plataformas gerenciadas (Supabase/Vercel) conforme o número de usuários cresce

### 5.2 — Infraestrutura, Máquinas Virtuais, Banco e Firewall na AWS
- [ ] **IAM (Identidade e Permissões):** criar usuário administrativo com MFA, nunca usar a conta *root* no dia a dia e aplicar princípio do menor privilégio
- [ ] **VPC, Subnets (Pública vs. Privada) e Security Groups (Firewall):** isolar o banco de dados em uma **subnet privada** (sem acesso direto da internet) e liberar portas apenas para a API/backend
- [ ] **EC2 (Máquinas Virtuais Linux):** criar instância, acessar via **SSH**, atualizar SO, configurar firewall e subir um serviço real
- [ ] **RDS (PostgreSQL gerenciado):** manutenção de banco, backups automáticos, *Point-in-Time Recovery*, criptografia em repouso (KMS) e em trânsito (SSL/TLS)
- [ ] **Arquitetura de Migração (Supabase → AWS):** entender defesa em profundidade (Firewall/VPC + Backend/API + RLS), tirar acesso direto do navegador a dados sensíveis e planejar migração segura (`pg_dump` / migrações)
- [ ] **CloudWatch:** acompanhar logs, uso de CPU/memória/disco e criar alarmes antes de o sistema cair

