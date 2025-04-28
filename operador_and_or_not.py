#  Operadores Lógicos 
# and (e) or (ou) not (não)
# and - Todas as condições precisam ser
# verdadeiras 
# Se qualquer valor for considerado falso 
# a expressão inteira será avaliada naquele valor
# são consideradas falsy (que você já viu)
# 0 0.0 '' Falsy
# Também existe o tipo None que é
# usado para representar um valor
entrada = input('[E]ntrar ou [S]air ?')
senhadigitada = input('Digite a senha')

senha_permitida = ('123456')

if entrada == 'E'or entrada == Entrar and senhadigitada == senha_permitida:
    print('Entrou')
else:  
    print('Saiu')

# Avaliação de curto circuito 
print(True and False and True)
print(Bool(0))
senha = input('Senha: ')
print(senha)