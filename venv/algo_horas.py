hora_inp = input('Digite a hora: ')
hora = int(hora_inp)

if hora <= 11:
    print('Bom dia!')

elif hora <= 17:
    print('Boa tarde!')

else:
    print('Boa noite!')