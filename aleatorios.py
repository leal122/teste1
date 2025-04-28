
'''
lista1 = [1, 2, 3, 4, 5, 4]

lista2 = [9, 10, 92, 79, 32]

nova_lista = lista1 + lista2

print(nova_lista[2:5])

print(len(nova_lista))

print(sorted(nova_lista, reverse=True))

print(sum(nova_lista))

print(min(nova_lista))

print(max(nova_lista))

nova_lista.append(200)

print(nova_lista)

nova_lista.pop()

nova_lista.pop(1)

nova_lista.insert(1, 5000)
print(nova_lista)

print(10 in nova_lista)
'''

lista = []

for i in range(5):
    bebida = input("Digite sua bebida: ")
    lista.append(bebida)
print(lista)