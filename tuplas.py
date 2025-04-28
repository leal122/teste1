'''
introdução ao desempacotamento + tuplas
tupla = lista imutavel

'''

_ ,nome_2 , *_ = ['maria', 'joão', 'fernando']   # o _ serve para apenas retirar os itens que não precisam

print(nome_2, _)

# tuplas

nome = 'maira', 'joão', 'fernando'
nome[1] = 'joana'  # vai voltar error, pois é imutavel 
print(nome) 

nomes = list(nome) # tranforma a tupla em lista
nomes = tuple(nomes) # transforma a lista de volta em tupla


# enumerate
# iteravel de lista

nomes = ['maria', 'joao', 'fernando']
nomes.append = ('fransisco')

nomes_enumerados = list(enumerate(nomes, start=28))

print(nomes_enumerados)
# nomes_indices = enumerate(nomes) retorna Id ou lista(enumerate(nomes) retorna lista)


for item in enumerate(nomes):
    for valor in item:
        print(valor)

# Ou

for indice, nome in enumerate(nomes):
    print(indice, nome)

