# Diário de Bugs (Seu Treino de Debugging)

Saber debugar não é decorar tudo — é **seguir um método calmo em vez de chutar**.

## Os 5 passos antes de pedir para a IA corrigir

1. **Reproduzir:** consigo fazer o erro acontecer de novo? Qual clique exato dispara o erro?
2. **Olhar as pistas:** o que apareceu no **Console** (F12) e na aba **Network** (F12)?
3. **Formular 1 hipótese:** antes de sair trocando código, qual é o meu palpite do que falhou? (Tela? Tipo de dado? Cache? Permissão no banco?)
4. **Isolar a causa raiz:** confirmar *onde* o valor virou errado (com `console.log` ou lendo o arquivo citado no erro).
5. **Registrar a lição:** copiar o arquivo [`_TEMPLATE-BUG.md`](./_TEMPLATE-BUG.md) e preencher em 3 minutos.

Cada ficha preenchida aqui vira um "anticorpo" contra bugs parecidos no futuro.
