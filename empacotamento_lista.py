# Empacotamento e desempacotamento de dicionarios
a , b = 1, 2 
a , b = b, a 

pessoa = {
    'nome': 'Patryck',
    'Sobrenome': 'Leal',

}

dados_pessoa = {
    'altura': 1.87,
    'nacionalidade': 'Brasileira',
}

pessoa_completa = {**pessoa, **dados_pessoa}


def mostro_argumentos_nomeados(*args, **kwargs):
    print('Não nomeados', args)
    
    for chave, valor in kwargs.items():
        print(chave, valor)

configuracoes = {
    'arg1': 22,
    'arg2': 12,
    'arg3': 44,
    'arg4': 35,
}
mostro_argumentos_nomeados(**configuracoes)