#def  multi(*args):
#    for numero in args:
#        return numero * numero

# multi(2, 3)

def par_impar(numero):
    multiplo_dois = numero % 2 == 0 

    if multiplo_dois == True:
        return f'{numero} é par'
    else:
        return f"{numero} é impar"

par_impar(3)