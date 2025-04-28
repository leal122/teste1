import random 

numero_secreto = random.randint(1, 100)

tentativas = 0 

while True: 
    palpite = int(input("Tente advinhar o numero secreto"))
    tentativas + 1 

    if palpite < numero_secreto:
        print("Muito Baixo, tente novamente")

    elif palpite > numero_secreto:
        print("Muito Alto, tente novamente")

    else: 
        print(f"Acertou!!!, o numero correto é {numero_secreto}/n o numero de tentativas foi {tentativas}")
        break