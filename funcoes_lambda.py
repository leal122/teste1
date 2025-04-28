'''
Função lambda é uma função como qualquer 
outra em python. porém são funções anônimas 
que contem apenas uma linha, ou seja tudo
deve ser contido dentro de uma unica expressão
'''
'''
lista = [
    {'nome': 'Luiz', 'Sobrenome': 'Almeida'},
    {'nome': 'Patrck', 'Sobrenome':'Leal'},
    {'nome': 'Fernando', 'Sobrenome':'Silva'},
    {'nome': 'Carla', 'Sobrenome': 'Rodrigues'},

]

lista.sort(key=lambda item['nome'])

for item in lista: 
    print(item)
'''

def executa(funcao, *args):
    return funcao(args)

def soma (x, y):
    return x + y 

def criar_multiplicador(multiplicador):
    def multiplica(numero):
        return numero * multiplicador
    return multiplica

duplica = criar_multiplicador(2)
multiplicacao = (lambda m: lambda n: n * m)    




