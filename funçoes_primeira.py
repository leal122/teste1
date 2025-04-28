'''
funções de primeira classe 
'''

def saudacao(msg):
    return msg 

def executa(funcao):
    return funcao()

saudacao_2 = saudacao(12, 23, 45)
v = executa(saudacao_2)