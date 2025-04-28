class Conta:
    def __init__(self, numero, saldo):
        self.__numero = numero
        self.__saldo = saldo    # __ deixa o atributo privado 

    def main():
        conta = Conta(1, 1000)
        saldo = conta._Conta__saldo
    
    if __name__ == "__main__":
    	main()


# metodo "decorator" property, só pode acessar o encapsulamento com o método decorator
# setter é um método que recebe um parametro que força todos as alterações a passar por ele 

class Conta:
    def __init__(self, numero):
        self.numero = numero
        self._saldo = 0
        
    @property
    def saldo(self):
        return self._saldo
    
    @saldo.setter
    def saldo(self, saldo):
        if saldo < 0:
            print ("saldo inválido")
        else:
            self._saldo = saldo
    def main():
      conta = Conta(1)
      conta.saldo = 1000 # usando o @saldo.setter
    print(f'saldo da conta = {conta.saldo}') # usando o @property
    
    if __name__ == "__main__":
       main()

'''
Uma boa prática implementada em todas as linguagens orientadas a objetos será a de definir
esses métodos apenas se realmente houver regra de negócios diretamente associada ao atributo.
Caso não haja, deve-se deixar o acesso aos atributos conforme definido na classe.

'''

