# list comprehension em Python 
# List comprehension é uma forma rápida para criar listas 
# a partir de iteraveis. 

import pprint 

lista = []
for numero in range(10): 
    lista.append(numero)

lista = [
    numero * 2
    for numero in lista if numero> 2

]

print(list(range(10)))

print(lista)




produtos = [
    {'nome': 'abaxaci', 'preco': 1.2},
    {'nome': 'nescau', 'preco': 2.4},
    {'nome': 'pedra', 'preco': 4.2},
    {'nome': 'farinha', 'preco': 1.6},
]

novos_produtos = [
    {**produto, 'preco': produto['preco'] * 1.05} 
    if produto['preco'] > 20 else {**produto}
    for produto in produtos 
]

print(*novos_produtos)
pprint.pprint(novos_produtos)


lista = []

for x in range(3):
    for y in range(3):
        lista.append((x, y))

pprint.pprint(lista)