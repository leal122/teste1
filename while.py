'''
Repetições 
while (enquanto)
Executa uma ação enquanto uma condição for verdadeira
Loop infinito = quando o codigo não tem fim 
break = parar loop 
continue = pular 
'''
condição = True 

while condição:
    nome = input('Qual o seu nome: ')
    print(f'Seu nome é {nome}')

    if nome == 'sair':
        break

contador = 0
while contador < 10:
    contador = contador + 1
    print('entrou')


print('saiu')

contador = 0 

while contador < 10:
    contador += 1 

    if contador == 5:
        print('não vou mostrar o numero 5')
        continue

    if contador <= 14 and contador == 34:
        print('não vou mostrar o' contador)
        continue 


    print(contador)

# while dentro de while 

qta_linhas = 5
qta_colunas = 5

linha = 1 
while linha <= 5:
    coluna = 1

    while coluna <= 5:
        print(f'({linha=}, {coluna=})')
        coluna += 1
    linha += 1 

print('Acabou')

