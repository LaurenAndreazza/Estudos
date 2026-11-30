# Metodos de Strings

## Input
 - O input printa uma mensagem que coleta um dado, obs input sempre deve ser acompanhando do tipo primitivo do dado int() ou bool(), caso não sempre será string

```python
message = input("Escreva o seu nome:")
print(f"Olá, {message}, tudo bem ? ")
```

## isnumeric()
- Gera True or False verificando se tem apenas numeros
```python
n= input("Digite um numero")
print (n.isnumeric())
```

## isalpha()
- Gera True or False verificando se o tem e apenas alfabetico (Letras)
```python
n= input("Digite uma letra")
print (n.isalpha())
```

## isalnum()
- Gera True or False verifica se tem letras e numeros 
```python
n= input("Digite algo")
print (n.isalphanumeric())
```