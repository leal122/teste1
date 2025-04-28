'''
Formatação básica de strings
s - strings
d - int
f - float
.<numero de digitos>f
x ou X  - Hexadecimal 
(Caracters)(><)^(Quantidade)
> - Esquerda
< - Direita 
^ - Centro 
Sinal - + ou = 
Ex.: 0>-100,.1f
Conversion flags - !r !s !a 
'''
variavel = 'ABC'
print(f'{variavel}')
print(f'{variavel: >10}')