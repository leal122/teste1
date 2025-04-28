numero_input = input('Digite um número: ')

numero = int(numero_input)

numero_par = numero % 2 == 0

if numero_par:
    print(f'O numero {numero} é par')
else:
    print(f'O numero {numero} é impar')

