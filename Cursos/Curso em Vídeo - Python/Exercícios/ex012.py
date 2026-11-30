valor = float(input("Digite o valor atual: "))
desconto = float(input("Digite o desconto a ser aplicado em %: "))

valor_final = valor - (valor*desconto/100)


print(f"O valor final é {valor_final} .")