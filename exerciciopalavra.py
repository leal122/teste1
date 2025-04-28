

palavra_secreta = 'perfume'

letra_acertada = ''
numero_tentativas = 0 




import os

palavra_secreta = 'perfume'

letra_acertada = ''
numero_tentativas = 0 

while True:
    letra_digitada = input('Digite uma letra: ')
    numero_tentativas += 1


    if len(letra_digitada) > 1:
        print('Digite apenas uma letra')
        continue

    if letra_digitada in palavra_secreta:
        letra_acertada += letra_digitada
    
    palavra_formada = ''
    
    for letra_certa in palavra_secreta:
        if letra_certa in letra_acertada:   
            palavra_formada += letra_certa
        else:
            palavra_formada += '*'
    
    print('Palavra formada:', palavra_formada)

        

    if palavra_formada == palavra_secreta:
        os.system('cls')
        print('Você ganhou, Parabéns!!')
        print('A palavra era:',palavra_secreta)
        print('Numero de tentativas', numero_tentativas)
        break

    
        



   

