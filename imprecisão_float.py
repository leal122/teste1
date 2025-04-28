'''
imprecisão de numeros de ponto flutuante 
Double precision floating point format IEEE 754



'''
import decimal

numero_1 = decimal.Decimal('0.1')  # classe decimal somente para numeros muito grande e tem que ser strings para funcionar
numero_2 = decimal.Decimal('0.2')
numero_3 = numero_1 + numero_2 
print(numero_3)
print(f'{numero_3:.2f}')   # função formate com 2 casas 
print(round(numero_3, 2))  # arredonda o numero_3 em duas casas 