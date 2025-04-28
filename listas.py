"""
Listas em Python
Tipo list - Mutavel
Suporta vários valores de qualquer tipo
Conhecimento reutiláveis - indices e fatiamento 
Métodos úteis: append, insert, pop, del, clear, extend, +
Create,Read, Update, Delete 
Criar, Ler, Alterar, apagar = lista[i]   (CRUD)

"""

 #         01234
 #        -54321

#string = 'ABCDE' # 5 caracters 

#variavel_lista = [] ou list()

#          0      1        2       3   
# lista = [123, False, 'Patryck', 1.32]
#         -4     -3       -2      -1

# print(variavel_lista[2]) o [] é o indice da lista, e o seu nome é "variavel_lista"

#indice  0  1  2  3  4
#[i]     
lista = [1, 2, 3, 4, 5]
lista[2] = 300   # transforma o indice 2 de 1 para 300 
del lista[3]   # apaga na lista da variavel lista o indice 3 
print(lista)   #  mudar o começo da lista ou o meio dependendo do tamanho da lista \ 
print(lista[1]) #  utiliza muito processamento e pode deixar mal otimizado o algoritmo
lista.append[6]  # adiciona o numero 6 ao final da lista 
lista.pop        # apaga o ultimo item da lista 
lista.append[7]  # repoe o 7 no final da lista 
lista.append('Patryck') # adiciona Patryck ao final da lista
ultimo_valor = lista.pop 
remover_meio = lista.pop(2) # remove o valor do indice 2 
del lista[-1] # apaga o indice -1(ultimo) da lista 
# lista.clear()  limpar a lista(apagar tudo)
lista.insert(0, 5) # inserir no indice 0 da lista o valor 5
print(lista, 'ultimo valor apagado = ', ultimo_valor)

lista_a = [1, 2, 3]
lista_b = [4, 5, 6]
lista_c = lista_a + lista_b # concatenar as listas
lista_a.extend(lista_b) # concatenar as listas
print(lista_c)
print(lista_a)


'''
for in com listas

'''

lista = ['helena', 'patryck', 'joao', 'maria']

for nome in lista: 
    print(nome)



       
                  
                        





