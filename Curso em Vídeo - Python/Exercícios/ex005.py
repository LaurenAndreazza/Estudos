num = int(input("Digite um numero: "))
antecessor = num - 1
sucessor = num + 1

print(f"Seu numero {num} tem como antecessor o {antecessor} e como sucessor {sucessor}")


# Ou tem essa opção, essa economiza mais memoria#


num = int(input("Digite um numero: "))

print(f"Seu numero {num} tem como antecessor o {num-1} e como sucessor {num+1}")
