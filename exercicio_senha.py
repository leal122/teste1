
primeiro_numero = input("digite um numero: ")

operador = input("Digite um operador +,-,%,*,**")

segundo_numero = input("digite outro numero: ")

primeiro_int = int(primeiro_numero)

segundo_int = int(segundo_numero)

adicao = (primeiro_int + segundo_int)
subtracao = (primeiro_int - segundo_int)
divisao = (primeiro_int / segundo_int)
multiplicacao = (primeiro_int * segundo_int)
exponeciacao = (primeiro_int ** segundo_int)

if operador == "+":
    print(adicao)
elif operador == "-":
    print(subtracao)
elif operador == "%":
    print(divisao)
elif operador == "*":
    print(multiplicacao)
elif operador == "**":
    print(exponeciacao)

else:
    print("Digite numeros inteiros")

    
