'''
Mostrar item por item na lista, o indice e o tipo do item

'''


lista = ['maria', 'joao', 'helena', 'patryck']


lista_nova = len(lista)
i = 0 

while i < lista_nova:
    print(lista[i], type(lista[i]))   # com while 
    i = i + 1



indices = range(len(lista)) # qualquer modificação tem que ser antes do range

for indice in indices:
    print(indice, lista[indice], type(lista[indice]))   # com for
