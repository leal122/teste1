import random 

lista = [1, 2, 3, 4, 5]

n = random.sample(lista,4)

print(n)

n = random.choice(lista)

print(n)

random.shuffle(lista)

valor = random.random()


print(f"o valor é {round(valor * 10, 4)}")

valor_1 = random.uniform(1,10)

print(valor_1)


lista = ["casa", "pamonha", "frango", "chave"]


for nome in lista:
    print(nome)


tupla = ("agua", 12,"frango",10,"asa")

tupla2 = (22, "aterro", 12, "xadrex")

juntas = tupla + tupla2

print(juntas[3:4])

print(juntas.count(12))

print("agua" in tupla)
