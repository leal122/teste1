'''
Flag (Bandeira) - Marcar um local
None = não valor
Is e is not = é ou não é (Tipo, valor, identidade)
Id
'''

v1 = 'a'
v2 = 'a'
print(id(v1))
print(id(v2))

condição = True
passou_no_if = None 

if condição:
    passou_no_if = True
    print('Faça Algo')
else:
    print('Não Faça Algo')

print(passou_no_if, passou_no_if is None)
print(passou_no_if, passou_no_if is not None)

if passou_no_if is None:
    print('Passou no if')

if passou_no_if is not None:
    print('Não passou no if')