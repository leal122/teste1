'''
Cuidado com os dados mutáveis
= - copiar o valor (imutaveis)
= - aponta para o mesmo valor na memoria 

'''

nome = 'Patryck'
noutra_variavel = nome 
nome = 'João'
print(nome)
print(noutra_variavel)


lista_a = [1, 2, 3]
lista_b = lista_a  # aponta para a mesma lista na memoria, mudanças posteriores afetam a lista_b
lista_b = lista_a.copy() # copia a lista para outra variavel, mudanças posteriores não afetam a lista_b
lista_a[0] = 100  # transforma o indice 0 da lista_a de 1 para 100, mudança posterior 
print(lista_b) # a lista_b ira mudar tambem, pois ela aponta para a mesma lista na memoria