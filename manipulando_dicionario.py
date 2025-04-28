'''
Manipulando chaves e valores em dicionarios
'''

pessoa = {}

pessoa['nome'] = 'Patryck'
lista = []

print(pessoa)
print(pessoa['nome'])
print(lista[''])

del pessoa['nome']

if pessoa.get('sobrenome') is None :
    print("Não existe")
else:
    print(pessoa['sobrenome'])