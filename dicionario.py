'''
Dicionário em python tipo (dict)
Dicionário são estruturas de dados do tipo 
par de 'chave' e 'valor
Chaves podem ser consideradas com o 'indice'
que vimos na lista e podem ser de tipos imutaveis
como: str, int, bool, tuple etc
o valor poder ser de qualquer tipo , incluindo outro
dicionário.
Usamos as chaves - {} - ou a classe dict para criar 
dicionários
Imutáveis: str, int, float, bool, tuple
Mutável: dict, list
'''

pessoa = {
    'nome': "Patryck",
    'sobrenome': "Leal",
    'Idade': 29,
    'altura': 1.87,
    'endereços': [
        {'rua': 'tal da tal', 'numero': 120304},
        {'rua': 'tal da tal', 'numero': 2220333},
    ],
}

print(pessoa['nome'])
print(pessoa['sobrenome'])