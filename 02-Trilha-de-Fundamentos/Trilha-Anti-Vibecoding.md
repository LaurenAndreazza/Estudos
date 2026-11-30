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
