class conta_bancaria:
    def __init__(self, nconta, titular, saldo= float(0)):
        self.nconta = nconta
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor
        print(f"Depósito de R$ {valor:.2f} realizado com sucesso.")

    def sacar (self, valor):
        if valor > self.saldo:
            print("Saldo insuficiente para saque.")
        else:
            self.saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado com sucesso.")
    
    def ver_saldo(self):
        print(f"Saldo atual: R$ {self.saldo:.2f}")

        