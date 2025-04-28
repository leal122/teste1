import os 

frase = "cocada"
letra_acertada = " "


while True:

    letra_digitada = input('Digite uma letra: ')

    if len(letra_digitada) > 1:
        print("Digite uma letra")
        continue 

    if letra_digitada in frase:
        letra_acertada += letra_digitada

        palavra_formada = " "

    for letra_secretra in frase:
        if letra_secretra in letra_digitada:
            palavra_formada += letra_secretra
            print(palavra_formada)

        else:
            print("*")

        print('palavra formada', palavra_formada)
        
    if palavra_formada = frase: 
        os.system('cls')
        print("Parabéns Você GANHOU")
        print('A palavre era:' frase)




    


