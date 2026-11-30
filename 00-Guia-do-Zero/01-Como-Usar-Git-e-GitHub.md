# Como Usar Git e GitHub (Guia do Zero Absoluto)

Se o terminal e o Git parecem um bicho de sete cabeças, relaxa: no dia a dia você só vai usar **5 comandos**.

---

## 1. Qual a diferença entre Git e GitHub?

- **Git** é o programa instalado no seu computador que funciona como uma **máquina do tempo** para os seus arquivos (salva "fotos" das suas mudanças).
- **GitHub** é o **site na nuvem** onde você guarda uma cópia dessas "fotos" (tipo um Google Drive feito para código e anotações).

---

## 2. Configuração única (você só faz 1 vez no computador)

### Passo A: Verificar se o Git está instalado
Abra o terminal do seu computador:
- **No Windows:** procure por **Git Bash** (ou **PowerShell** / **Prompt de Comando**). Se não tiver o Git instalado, baixe em [git-scm.com](https://git-scm.com/downloads) e clique em "Next" até concluir.
- **No Mac:** abra o app **Terminal**.

Digite e aperte Enter:
```bash
git --version
```
Se aparecer algo como `git version 2.xx.x`, já está instalado!

### Passo B: Dizer para o Git quem você é
Rode estes dois comandos (usando o mesmo e-mail da sua conta do GitHub):
```bash
git config --global user.name "Lauren Andreazza"
git config --global user.email "seu-email-do-github@exemplo.com"
```

---

## 3. Baixar este repositório para o seu computador (só faz 1 vez)

Escolha uma pasta no seu computador onde você quer deixar seus estudos (por exemplo, `Documentos`):

```bash
cd Documents
git clone https://github.com/LaurenAndreazza/Estudos.git
cd Estudos
```

> **O que acabou de acontecer?** O `git clone` criou uma pasta chamada `Estudos` no seu computador com tudo que existe aqui no GitHub, já conectada com a nuvem.

---

## 4. Como subir uma planilha (ou qualquer arquivo) pelo Git

Sempre que quiser enviar uma planilha (`.xlsx` ou `.csv`) ou uma nota nova para o GitHub, siga estes **5 passos na ordem**:

### Passo 1 — Coloque a planilha dentro da pasta do repositório
Usando o gerenciador de arquivos normal do Windows/Mac, copie ou arraste sua planilha para dentro da pasta:
```text
Estudos/05-Planilhas-e-Arquivos/
```
*(Dica: prefira nomes sem acento nem espaços, por exemplo `cronograma-estudos.csv` ou `controle-bugs.xlsx`.)*

### Passo 2 — Abra o terminal dentro da pasta `Estudos`
No Windows, você pode clicar com o botão direito dentro da pasta `Estudos` → **Abrir no Terminal** (ou **Git Bash Here**).  
Se já estiver no terminal, entre na pasta com `cd caminho/para/Estudos`.

### Passo 3 — Veja o que o Git detectou (`git status`)
```bash
git status
```
Você vai ver o nome da sua planilha em **vermelho** (em *Untracked files*). Isso significa: *"Oi, vi um arquivo novo aqui, mas ainda não coloquei na caixa de envio."*

### Passo 4 — Coloque o arquivo na "caixa" e tire a "foto" (`git add` + `git commit`)
Para adicionar só a planilha:
```bash
git add "05-Planilhas-e-Arquivos/nome-da-sua-planilha.xlsx"
```
*(Ou, se quiser adicionar todas as mudanças que você fez na pasta de uma vez, use `git add .` — repare no ponto no final!)*

Agora crie o "carimbo" explicando o que você está subindo:
```bash
git commit -m "Adiciona planilha de estudos"
```

### Passo 5 — Envie para o GitHub (`git push`)
```bash
git push
```
Na primeira vez, o navegador pode abrir pedindo para você fazer login no GitHub — clique em autorizar.  
Pronto! Recarregue a página do repositório no GitHub e sua planilha vai aparecer lá dentro de `05-Planilhas-e-Arquivos/`.

---

## 5. E quando EU (a IA) ou você editar algo direto no GitHub?

Antes de começar a trabalhar no seu computador em outro dia, rode **sempre** este comando para puxar as novidades da nuvem para o seu PC:

```bash
git pull
```

---

## Resumo de bolso (os 5 comandos da vida real)

| Comando | Tradução para português humano |
| :--- | :--- |
| `git pull` | "Puxa as novidades do GitHub para o meu computador" |
| `git status` | "Me mostra o que eu mexi ou adicionei aqui" |
| `git add .` | "Coloca tudo que eu mexi dentro da caixa de envio" |
| `git commit -m "mensagem"` | "Fecha a caixa e cola uma etiqueta explicando o que tem dentro" |
| `git push` | "Manda a caixa fechada lá para o GitHub" |

---

## Erros comuns de iniciante (e como resolver sem pânico)

- **`fatal: not a git repository`** → Você não está dentro da pasta `Estudos`. Use `cd Estudos` e tente de novo.
- **`rejected / fetch first`** → Tem coisa nova no GitHub que ainda não está no seu PC. Rode `git pull` primeiro e depois `git push`.
- **Dica sobre planilhas (`.xlsx` vs `.csv`):**
  - `.xlsx` (Excel) sobe normalmente no GitHub, mas o GitHub não consegue mostrar uma prévia bonitinha nem comparar célula por célula o que mudou.
  - `.csv` (Valores separados por vírgula — você pode exportar do Excel ou Google Sheets como `.csv`) **aparece como uma tabela linda direto no GitHub** e ainda mostra exatamente qual linha você mudou a cada commit!
