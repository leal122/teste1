perguntas = [
    {
        'Pergunta': 'Quanto é 2+2?',
        'Opções': ['1', '3', '4', '5'],
        'Resposta': '4',
    },
    {
        'Pergunta': 'Quanto é 5*5?',
        'Opções': ['25', '55', '44', '35'],
        'Resposta': '25',
    },
    {
        'Pergunta': 'Quanto é 10/2?',
        'Opções': ['6', '8', '5', '4'],
        'Resposta': '5',
    },
]

qtd_acertos = 0 

for pergunta in perguntas: 
    print('Pergunta:', pergunta['Pergunta'])
    print()

    Opções = pergunta['Opções']

    for i, opção in enumerate(Opções):
        print(f'{i}) {opção}')
    print()

    escolha = input('Escolha uma opção: ')

    acertou = False 

    if escolha.isdigit():
        escolha_int = int(escolha)

        if 0 <= escolha_int < len(Opções):  # Corrigindo a validação do índice
            if Opções[escolha_int] == pergunta['Resposta']:  # Acessando a opção corretamente
                acertou = True

    print()
    if acertou:
        qtd_acertos += 1
        print('Acertou!')
    else:
        print('Errou!')

    print()

print(f'Você acertou {qtd_acertos} de {len(perguntas)} perguntas.')


