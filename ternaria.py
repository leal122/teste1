cpf = input("Digite o cpf para checar a validade")

cpf_str = str(cpf)

nove_digitos = cpf_str[:9]

contador_regressivo = 10 
resultado = 0 

for i in range(9):
    resultado += int(cpf_str[i]) * contador_regressivo
    contador_regressivo -= 1 

digito_1 = (resultado * 10) % 11
digito_1 = digito_1 if digito_1 <= 9 else 0 

dez_digitos = nove_digitos + str(digito_1)

contador_regressivo_2 = 11 
resultado_2 = 0 

for i in range(10):
    resultado_2 += int(dez_digitos[i]) * contador_regressivo_2
    contador_regressivo_2 -= 1 

digito_2 = (resultado_2 * 10) % 11
digito_2 = digito_2 if digito_2 <= 9 else 0 

cpf_validado = cpf[:9] + str(digito_1) + str(digito_2)
if cpf_validado == cpf_str:
    print("CPF valido")
else: 
    print("CPF invalido")