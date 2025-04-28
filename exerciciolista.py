'''
Faça uma lista de comprar com listas
O usuario dever ter a possibilidade de 
inserir, apagar e listar itens da lista de compras.
Não permita que o programa quebre com erros de indices 
inexistentes na lista 

'''

lista_compras = []

while true:
    print("Selecione uma opção:")
    opcao = input("[i]nserir item, [a]pagar item, [l]istar itens: ")

    if opcao == "i":
        item = input("Insira o item: ")
        lista_compras.append(item)
        print(f"Item {item} adicionado com sucesso!")





