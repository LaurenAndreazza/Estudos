num = int(input("Digite o número para saber a tabuada: "))

print(f"- Tabuada do {num} -")
for i in range(1, 11):
    resultado = num * i
    print(f"{num} x {i} = {resultado}")


#Para cada I no range de 1 a 11 (1 a 10), resultado é igual a num vezes i e ele printa ate acabar o range
#