cotacao_dolar = float(input("Qual a cotação do dolar hoje? "))

real = float(input("Quantos reais você deseja converter?"))

carteira_digital = real/cotacao_dolar

print(f"Você possui ${carteira_digital:.2f} na sua carteira em dolar")