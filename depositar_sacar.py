class Conta:
    def __init__(self, numero, cpf, nomeTitular, saldo):
        self.numero = numero
        self.cpf = cpf
        self.nomeTitular = nomeTitular
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor
    def sacar(self, valor):
    if self.saldo >= valor:
            self.saldo -= valor
        else:
            print("Saldo insuficiente")
    def sacar(self, valor):
        if self.saldo >= valor:
            self.saldo -= valor
        else:
            print("Saldo insuficiente")

    def gerar_extrato(self):
        print(f"numero: {self.numero} \n cpf: {self.cpf}\nsaldo: {self.saldo}")     

    def main():
        c1 = Conta(1,1,"Fernando",0)
        c1.depositar(300)
        saque = c1.sacar(400)
        c1.gerar_extrato()
        print(f"O saque foi realizado! {saque}")

    def main():
        c2 = Conta(2,4, "Maria", 9)
        c2.depositar(500)
        saque = c2.sacar(200)
        c2.gerar_extrato()
        print(f"O saque foi realizado! {saque}")

    def main():

    

    if __name__ == "__main__":
      
    main()
'''
Banco de dados de varias contas 

from Conta import Conta
conta1 = Conta(1, 123, 'Joao',0)
conta2 = Conta(3, 456, 'Maria',0)

'''