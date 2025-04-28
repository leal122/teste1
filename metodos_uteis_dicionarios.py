import copy 

pessoa = {
    'nome': 'Patryck',
    'sobrenome': 'Leal',
}

print(len(pessoa))  #retorna a quantidade de chaves 
print(pessoa.keys()) #retorna um dict keys com as chaves 
print(tuple(pessoa.keys()))
print(list(pessoa.keys()))
print(pessoa.values)

for chave in pessoa:
    print(chave)

print(list(pessoa.items()))

pessoa.setdefault('idade', 0) #cria essa chave e da esse valor caso ela não exista 


d1 = {
    'casa': 'alvenaria',
    'numero': 23,
}

d2 = d1.copy() # copia o dicionario d1 para o d2 
d2 = copy.copy(d1) # Mesma coisa 
d2 = copy.deepcopy(d1) # a copia que está na variavel d2 não interfere na d1

d2['casa'] = 'pamonha'

print(d1)