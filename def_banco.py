from datetime import date
class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.nascimento = idade 
# Um método de classe para criar
# Um objeto Pessoa através do ano de nascimento 
@classmethod
def apartirAnoNascimento(cls, nome, ano):
    return cls(nome, date.today().year - ano)
#Metodo estático 
@staticmethod
def ehMaiorDeIdade(idade):
    return idade >= 18
pessoa1 = Pessoa('Maria', 26) 
pessoa2 = Pessoa.apartirAnoNascimento('ana', 2006)
print(pessoa1.idade)
print(pessoa2.idade)
#Imprimir Resultado 
print(Pessoa.ehMaiorDeIdade(17))
