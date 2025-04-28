frase = 'bumbum guloso'

asteristico = ''
i = 0
for letra in frase:
    print(letra)
    asteristico = print(f'*{letra}')

'''
For + Range

range -> range(start, stop, step)

'''

"""
Iteraveis -> str, range, etc (_____iter_____)
Iterador -> quem sabe entregar um valor por vez
next -> me entrega o proximo valor
iter -> me entrega seu iterador
"""

numeros = range(10)
numeros = range(1, 10)

texto = 'Python'

# Funcionamento do for 

# for letra in texto 

texto = "python"

iterador = iter(texto)

while True:
    try:
        print(next(iterador))  # next -> me entrega o proximo valor
    except StopIteration:    # Nome do erro que o interador chegou no final 
        break
    