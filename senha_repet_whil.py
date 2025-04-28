senha = 1234

senha_digitada = ''

repeticoes = 0 

while senha != senha_digitada:
    senha_digitada = int(input('Digite a senha: '))
    repeticoes += 1
    if senha_digitada!= senha:
        print('Senha incorreta')
    else:
        print('Senha correta')
    if repeticoes == 3:
        print('Você errou 3 vezes, o programa será finalizado')
        break
print(f'Repeticoes: {repeticoes}')

