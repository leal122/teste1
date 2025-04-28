'''
Operadores de atribuição 
= += -= *= /= //= **= %=
'''

#contador = 0 

#   while contador += 1

#    if contador == 3 and contador <= 4:
#       print('pulei o 3')
#       continue 

#    if contador == 5:                                                                  
#     break
#   print(contador)
#print('acabou')

#qtd_linhas = 5
#qtd_colunas = 5

#linha = 1 
#while linha <= qtd_linhas:
    #coluna = 1 
    #while coluna <= qtd_colunas:
        #print(f'{linha=}, {coluna=}')
        #coluna += 1

    #linha += 1 

#print('Acabou')

#  interando strings com while 
#      01234567891011
#nome = 'Patryck Vieira'
#     121110987654321


#indice = 0 

#while indice < len(nome):
    #letras_nome = nome[indice]
    #print(f'{indice=}, {letras_nome=}')
    #indice += 1


'''Calculadora com While'''

while True:
    numero_1 = input('Digite um numero: ')
    numero_2 = input('Digite outro numero: ')

    operador = input('Digite o operador: (+-*/): ')
    numeros_validos = None
    num_1_float = 0
    num_2_float = 0

    try :
        num_1_float = float(numero_1)
        num_2_float = float(numero_2)
        numeros_validos = True
        
    except:
        numeros_validos = None

    if numeros_validos is None:
         print('Um ou mais dos numeros não é um número')

         operadores_permitidos = '+-/*'

         if operador not in operadores_permitidos:
             print('Operador invalido')
             continue
         
         if len(operador) > 1: 
             print('Digite apenas um operador')
             continue   
         
         print('Realizando operação')
         
         if operador == '+':
             print('{num_1_float} + {num_2_float}, resultado: {num_1_float + num_2_float}')

         elif operador == '-':
             print('{num_1_float} - {num_2_float}, resultado: {num_1_float - num_2_float}')

         elif operador == '*':
             print('{num_1_float} * {num_2_float}, resultado: {num_1_float * num_2_float}')

         elif operador == '/':
              print('{num_1_float} / {num_2_float}, resultado: {num_1_float / num_2_float}')
        

         else:
             print('Operador ou Numero invalido')

         sair = input('Deseja sair? [s]air ').lower().startswith('s')

    if sair is True:
        break
    
 



