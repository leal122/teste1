lista = []



while True:
    item = int(input("Digite 1 para colocar na lista ou 2 para ver a lista"))   


    if item == 1:
        prompt = input('Digite o que deseja colocar')
        lista.append(prompt)

    elif item == 2:
        for i in lista:
            print(i)