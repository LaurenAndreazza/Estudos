import random

class Veiculo:
    
    def __init__(self, marca, cor, ano):
        self.marca = marca
        self.cor = cor 
        self.ano = ano
    
    def __str__(self):
        return f"Marca: {self.marca}, Cor: {self.cor}, Ano: {self.ano}"

class DuasRodas(Veiculo):
    
    pass

class QuatroRodas(Veiculo):
   
    def __init__(self, marca, cor, ano, potencia):
        super().__init__(marca, cor, ano)
        self.potencia = potencia
    
    def __str__(self):
        return f"{super().__str__()}, Potência: {self.potencia}cv"


class Motocicleta(DuasRodas):
    
    def __init__(self, marca, cor, ano, cilindradas):
        super().__init__(marca, cor, ano)
        self.cilindradas = cilindradas
     
    def __str__(self):
        return f"Motocicleta | {super().__str__()}, Cilindradas: {self.cilindradas}cc"

class Bicicleta(DuasRodas):
   
    def __init__(self, marca, cor, ano, aro):
        super().__init__(marca, cor, ano)
        self.aro = aro
    
    def __str__(self):
        return f"Bicicleta | {super().__str__()}, Aro: {self.aro}"
        
class Carro(QuatroRodas):
   
    def __init__(self, marca, cor, ano, potencia, portas):
        super().__init__(marca, cor, ano, potencia)
        self.portas = portas

    def __str__(self):
        return f"Carro | {super().__str__()}, Portas: {self.portas}"


def sortear_e_exibir(lista_de_veiculos, nome_categoria):
    
    print(f"--- Sorteando um(a) {nome_categoria}... ---\n")
    
    if not lista_de_veiculos:
        print(f"A lista de '{nome_categoria}' está vazia.")
        return

    veiculo_sorteado = random.choice(lista_de_veiculos)
    
    print("O veículo foi:")
    print(veiculo_sorteado)
    print("-" * 40 + "\n")


if __name__ == "__main__":

    print("=== Sistema de Sorteio de Veículos ===\n")


    lista_bicicletas = [
        Bicicleta("Caloi", "Rosa Pink", 2020, "29"),
        Bicicleta("Monark", "Vermelha", 2019, "26"),
        Bicicleta("Sense", "Cinza", 2022, "29"),
        Bicicleta("Oggi", "Preta/Verde", 2023, "29"),
        Bicicleta("Specialized", "Branca", 2021, "27.5"),
        Bicicleta("Trek", "Azul Marinho", 2024, "29"),
        Bicicleta("Houston", "Laranja", 2018, "26")
    ]

    lista_motocicletas = [
        Motocicleta("Honda", "Preto", 2023, 160),
        Motocicleta("Yamaha","Cinza Chumbo", 2022, 250),
        Motocicleta("Kawasaki", "Verde", 2022, 400),
        Motocicleta("BMW", "Branca/Azul", 2023, 1250),
        Motocicleta("Suzuki", "Azul", 2021, 750),
        Motocicleta("Ducati", "Vermelha", 2024, 959),
        Motocicleta("Royal Enfield", "Preta Fosca", 2023, 350)
    ]

    lista_carros = [
        Carro("Volkswagen", "Azul", 1970, 46, 2),
        Carro("Fiat", "Prata", 2022, 77, 4),
        Carro("Chevrolet", "Vermelho", 2023, 116, 4),
        Carro("Hyundai", "Branco", 2020, 120, 4),
        Carro("Ford", "Preto", 2019, 176, 4),
        Carro("Toyota", "Cinza", 2024, 177, 4)
    ]

    def sorteio (sortear_e_exibir, lista_bicicletas, lista_motocicletas, lista_carros):
        while True:
            print("Bem-vindo ao sistema de sorteio de veículos!")
            print("Escolha uma opção:")
            print("1. Sortear Bicicleta")
            print("2. Sortear Motocicleta")
            print("3. Sortear Carro")
            print("4. Sair")
            escolha = input("Digite o número da sua escolha: ")
            if escolha == '1':
                sortear_e_exibir(lista_bicicletas, "Bicicleta")
            elif escolha == '2':
                sortear_e_exibir(lista_motocicletas, "Motocicleta")
            elif escolha == '3':
                sortear_e_exibir(lista_carros, "Carro")
            elif escolha == '4':
                print("Encerrando o sistema de sorteio. Até mais!")
                break
            else:
                print("Operação Inválida. Tente novamente.\n")

sorteio(sortear_e_exibir, lista_bicicletas, lista_motocicletas, lista_carros)