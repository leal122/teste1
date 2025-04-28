'''
interando strigs com while
'''
#       0123456
#nome = 'patryck'
#      -7654321
#print(nome[-1])




'''qtd_colunas = 5

qtd_linhas = 5 


colunas = 1 
while colunas <= qtd_colunas:
    linhas = 1
    while linhas <= qtd_linhas:
        print(f'{linhas=}, {colunas=}')
        linhas += 1
    colunas += 1

    print("acabou")

nome = "Patryck"'''


"""indice = 0 
while indice < len(nome):
    letras_nome = nome[indice]
    print(f'{indice=}, {letras_nome=}')
    indice += 1"""

while True:
    login = input('Você quer logar? [s]sim ou [n]não: ')
    if  login == 'sair' or login == 'n':
        break
        
    numero_1 = input('Digite um número: ')
    numero_2 = input('Digite outro número: ')
    operacao = input('Digite a operação(+,-,*,/): ')

    numeros_validos = None

    try:
        numero_1 = float(numero_1)
        numero_2 = float(numero_2)
        numeros_validos = True

    except:
        numeros_validos = None

    if numeros_validos is None:
        print('Um ou ambos números não são válidos')
        continue    
    
    operadores_permitidos = ['+','-','*','/']

    if operacao not in operadores_permitidos:
        print('Digite apenas +,-,*,/')
        continue

    if len(operacao) > 1:
        print('Digite apenas um operador')
        continue

    print('Realizando operação...')

    if operacao == '+':
        print(numero_1 + numero_2)
    elif operacao == '-':
        print(numero_1 - numero_2)
    elif operacao == '*':
        print(numero_1 * numero_2)
    elif operacao == '/':
        print(numero_1 / numero_2)


    sair = input('Deseja sair? [s]air ').lower().startswith('s')
    if sair:
        break

    


    

    