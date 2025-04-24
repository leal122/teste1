

while True: 
    lista = []
    começo = input("Deseja listar = y ou sair = s")
    item = input("Digite o item para o coloca-lo na lista: ")

    if item.lower() == "s":
        break 

    else:
        lista.append(item)

    for i in enumerate(lista):
        print(f"O indice é {i}")

    print(f"o item: {item}, foi colocado na lista: {lista}")