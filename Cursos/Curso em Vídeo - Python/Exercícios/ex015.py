dias = int(input("Quantos Dias voce andou com o carro ?"))
km = int(input("Quantos KM rodou?"))

valor_final= (dias*60) + (km*0.15) #Porra lauren nao tem virgula no python

print(f"Você gastou esse valor {valor_final}")