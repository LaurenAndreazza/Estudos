# Entrada e Saída de Dados em Python

## 1. Entrada de Dados: `input()`
A função `input()` lê dados inseridos pelo usuário no terminal sempre no formato de texto (`str`).
Para utilizá-los em cálculos aritméticos, é necessário converter explicitamente o tipo primitivo.

```python
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
preco = float(input("Digite o valor do produto: "))