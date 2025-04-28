'''
Faça uma lista de comprar com listas
o usuario deve ter a possibilidade de 
inserir, apagar e listar valores da sua lista
não permita que o programa quebre com 
erros de indice

'''
import os 

lista = []

while True:
    opcao = input('Digite [i]nserir [a]pagar [l]istar [s]air: ')

    if opcao == 'i':
        os.system('cls')
        valor = input('Digite o valor:')
        lista.append(valor)
    elif opcao == 'a':
        os.system('cls')
        indice = input('Digite o indice a ser apagado:')

        try:
             indice = int(indice)
             del lista[indice]
        except TypeError or IndexError:
            print('Não é um numero inteiro ou o indice não existe')
            continue


       
    elif opcao == 'l':
        os.system('cls')

        if len(lista) == 0:
             print('A lista está vazia')
        for i , numero in enumerate(lista):
            print(i , numero)

    
        print(lista)
    elif opcao =='s':
        break
    else:
        print('Escreva i , a , l ou s')