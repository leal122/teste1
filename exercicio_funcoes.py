
def execute(funcao):
    return funcao

def multi(numero):
    nume = int(numero)
    variavel = print("Deseja multiplicar por 2,3 ou 4 ?")
    number = print("Digite o numero")
    print(number)
    print(variavel)
    if variavel == 2:
        return number * 2 
    elif variavel == 3:
        return number * 3 
    else:
        return number * 4
            
execute(multi)