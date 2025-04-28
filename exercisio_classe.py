class Pessoa:
    def __init__(self, nome, idade, salario):
        self.set_nome = nome
        self.set_idade = idade
        self.set_salario = salario
    def set_nome(self, nome):
        self.nome = nome

    def set_idade(self, idade):
        self.idade = idade

    def set_salario(self, salario):
        self.salario = salario 

    def get_nome(self):
        return self.nome 
    
    def get_idade(self):
        return self.idade
    
    def get_salario(self):
        return self.salario
    
    def imprimir(self):
        print(f'Pessoa é {self.get_nome()}, tem {self.get_idade()} de idade e ganha {self.get_salario()}')
    

    pessoa1 = ("Musashi", 46, 1000)
    pessoa2 = ("Fernando", 32, 2000)
    pessoa1.imprimir()


