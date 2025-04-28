class conta():
    def __init__(self, nome, idade, saldo):
        self.nome = nome 
        self.idade = idade 
        self.saldo = saldo 

    def sacar(self, valor):
        if self.saldo < valor:
            return False
        else:
            self.saldo -= valor

    def depositar(self, valor):
        self.saldo += valor 

    def transferencia(self, conta_destino, valor ):
        if self.saldo < valor:
            print("Saldo insuficiente")

        else:
            conta_destino(valor)
            self.saldo -= valor
            print(f"Transferencia realizada com sucesso {self.saldo}")

    def gerar_extrato(self):
        print(f"seu saldo é {self.saldo}, você pretende sacar {self.sacar} ou depositar {self.depositar} ?")


    def main():
        conta = ('Patryck' 28, 300) 
        conta.depositar(300)
        conta.gerar_extrato 
        print('O saque foi realizado{sacar}')

    
    