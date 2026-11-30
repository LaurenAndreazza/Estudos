# Glossário Sem Medo

Sempre que esbarrar numa palavra técnica estranha, volte aqui (e adicione palavras novas que aprender!).

---

## Sobre Git e GitHub

- **Repositório (repo):** uma pasta de projeto controlada pelo Git.
- **Branch (ramo):** uma "linha do tempo paralela" onde você faz mudanças sem quebrar a versão principal (`main`).
- **Commit:** uma "foto" salva das mudanças que você fez, com uma mensagem explicando o porquê.
- **Push:** enviar seus commits do computador para o GitHub.
- **Pull:** baixar commits novos do GitHub para o seu computador.
- **Pull Request (PR):** um pedido formal no GitHub para juntar (fazer *merge*) as mudanças de uma branch na branch principal (`main`).

---

## Sobre como um Software Web funciona

- **Frontend:** tudo o que roda no navegador da pessoa (telas, botões, formulários, cores). No seu projeto: **React + TypeScript + Tailwind**.
- **Backend / Banco de Dados:** onde os dados ficam guardados com segurança e onde regras sensíveis acontecem. No seu projeto: **Supabase** (banco Postgres + autenticação + Edge Functions).
- **API / Requisição HTTP:** a "conversa" entre o navegador (Frontend) e o servidor/banco (Backend). Toda resposta vem com um código numérico:
  - `200` / `201` → Deu tudo certo!
  - `400` → Você mandou algo no formato errado.
  - `401` → Não está logado (sem permissão de autenticação).
  - `403` → Está logado, mas não tem permissão para ver/alterar isso (muito comum em regras RLS do Supabase!).
  - `404` → Não encontrou o endereço ou item pedido.
  - `500` → Erro interno no servidor.

---

## Sobre Ferramentas de Debugging

- **DevTools (F12 no navegador):** o "raio-X" do seu site. As duas abas que você mais vai usar:
  - **Console:** mostra erros em vermelho que aconteceram no código da tela.
  - **Network (Rede):** mostra cada conversa entre o site e o banco/servidor (e o código `200`, `401`, `403`, `500` de cada uma).
- **Stack Trace:** aquela "tripa" de linhas vermelhas quando algo dá erro. Ela não é para assustar — ela é um mapa dizendo **qual arquivo** e **qual número de linha** quebrou.
- **Cache:** memória temporária para o site não ter que buscar tudo no banco toda hora (no seu projeto, quem gerencia isso é o **TanStack Query**). Às vezes um bug é só cache desatualizado!
- **TypeScript:** JavaScript com "etiquetas de tipo" (dizendo se algo é texto, número, lista ou objeto). Quando o TypeScript reclama em vermelho, ele está tentando te avisar de um bug *antes* do usuário ver.
