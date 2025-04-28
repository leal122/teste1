nome = input('Digite o seu nome: ')

numero_letras = len(nome)

numeros = int(numero_letras)

if numeros > 1: 
    if numeros <= 4:
        print(f'Seu nome é curto')
    elif numeros <= 8:
        print(f'Seu nome é normal')
    else:
        print(f'Seu nome é muito grande')

else:
    print('Você não digitou nada')