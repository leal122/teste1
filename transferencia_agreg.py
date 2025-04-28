#Cliente Cadastro

class Cliente:
    def __init__(self,cpf,nome,endereco):
        self.cpf = cpf
        self.nome = nome
        self.endereco = endereco


#Algoritimo de Sistema de conta
class Conta:
   def __init__(self, clientes, numero, saldo):
         self.clientes = clientes
         self.numero = numero
         self.saldo = saldo
   def depositar(self, valor):
      self.saldo += valor
   def sacar(self,valor):
      if self.saldo < valor:
         return False
      else:
         self.saldo -= valor
         return True
   def transfereValor(self,contadestino,valor):
      if self.saldo < valor:
         return ("Não existe saldo suficiente")
      else:
         contadestino.depositar(valor)
         self.saldo -= valor
         return("Transferencia Realizada")
class Conta:
   def __init__(self, clientes, numero, saldo):
      self.clientes = clientes
      self.numero = numero
      self.saldo = saldo

      self.clientes = clientes
      self.numero = numero
      self.saldo = saldo
   def depositar(self, valor):
      self.saldo += valor
   def sacar(self,valor):
      if self.saldo < valor:
         return False
      else:
         self.saldo -= valor
         return True
   def transfereValor(self,contadestino,valor):
      if self.saldo < valor:
         return ("Não existe saldo suficiente")
      else:
         contadestino.depositar(valor)
         self.saldo -= valor
         return("Transferencia Realizada")  
      

from .contas import Conta
from .clientes import Cliente
cliente1 = Cliente(123, "Joao", "Rua 1")
cliente2 = Cliente(345, "Maria","Rua 2")
conta1 = Conta([cliente1,cliente2], 1,0) 
conta1.gerarsaldo()
conta1.depositar(1500)
conta1.sacar(500)
conta1.gerarsaldo()

#Extrato 
class Extrato:
        def __init__(self):
               self.transacoes = []

def extrato(self, numeroconta):
        print(f"Extrato : {numeroconta} \n")
        for p in self.transacoes:
                 print(f"{p[0]:15s} {p[1]:10.2f} {p[2]:10s} {p[3].strftime('%d/%b/%y')}")
