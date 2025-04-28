'''
split e join com list e str
split - divide uma string (retorna list)
join - junta uma string

'''
frase = '  O rato roeu    , a roupa do rei de roma       '
lista_palavras_cruas = frase.split(,) # a virgula é o separador

lista_palavras = []
for i, frase in enumerate(lista_palavras):
    lista_palavras.append(lista_palavras_cruas[i].strip())  # lstrip corta do lado esquerdo
                                       # rstrip corta do lado direito
#print(lista_palavras_cruas)
#print(lista_palavras)
frases_unidas = '-'.join(lista_palavras) # join apenas com iteraveis
print(frases_unidas)