# Como Abrir Este Repositório no Obsidian

Você não precisa criar nada separado: **a mesma pasta `Estudos` que você baixou com `git clone` já é o seu cofre do Obsidian!**

## Passo a passo

1. Baixe e instale o [Obsidian](https://obsidian.md/) (é gratuito).
2. Abra o Obsidian e clique em **"Abrir pasta como cofre"** (*Open folder as vault*).
3. Selecione a pasta `Estudos` que você clonou no seu computador.
4. Pronto! Todas as pastas (`00-Guia-do-Zero`, `01-Mapa-do-Sistema`, `02-Trilha-de-Fundamentos`, etc.) já vão aparecer na barra lateral esquerda.

## Como salvar suas anotações do Obsidian no GitHub

Quando terminar de estudar e escrever suas notas no Obsidian:

1. Abra o terminal na pasta `Estudos`.
2. Rode os 3 comandos:
   ```bash
   git add .
   git commit -m "Anotações de estudo do dia"
   git push
   ```
3. Pronto! Eu (aqui no chat) já consigo ler tudo o que você escreveu e continuar os estudos de onde você parou.

> **Dica futura:** quando você já estiver confortável com o Git no terminal, pode instalar o plugin comunitário **Obsidian Git** dentro do Obsidian para fazer commit/push com um clique — mas vale aprender os 3 comandos no terminal primeiro para perder o medo!
