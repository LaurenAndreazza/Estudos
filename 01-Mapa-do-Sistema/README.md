# Mapa do Sistema

Use esta pasta para desenhar e explicar, **com as suas próprias palavras**, como cada parte do seu software funciona.

> **⚠️ Lembrete:** antes de anotar nomes reais de tabelas, rotas internas ou regras de negócio do seu software aqui, confirme que este repositório está configurado como **Private** no GitHub.

## Como mapear uma funcionalidade (Modelo)

Para cada fluxo importante (ex.: Login, Cadastro, Criação de item, Pagamento), crie um arquivo `.md` respondendo:

1. **Onde começa na tela?** (Qual página/botão a pessoa clica?)
2. **Qual arquivo React cuida dessa tela?**
3. **Como os dados vão e voltam?** (Usa React Query? Chama o Supabase direto ou uma função?)
4. **Onde isso é salvo no banco?** (Qual tabela?)
5. **O que pode dar errado nesse caminho?** (Ex.: sem permissão, campo vazio, cache não atualizou)

## Fluxos para mapear primeiro

- [ ] Autenticação (Login / Logout / Sessão)
- [ ] Rota principal do painel
- [ ] Uma ação de salvar/editar dados
- [ ] Um fluxo de visualização pública/externa
- [ ] Pagamento / Assinatura
