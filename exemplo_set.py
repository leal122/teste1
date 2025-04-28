
numero1 = {1, 3 ,4 ,5 ,3,3}

numero2 = {1, 2, 3, 4, 5, 6}

numero1.add(7)

numero1.remove(1) # Lança um erro (keyerror) se o elemento não existir

numero1.discard(4) # Não lança erro se o elemento não existir 
 
print(numero1.union(numero2))  # une duas listas 


print(numero1 & numero2) # Interseção / Retorna os numeros em comum 

print(numero1 - numero2) # Itens presentes apenas no set da esquerda 

print(numero1 ^ numero2) # Diferença simétrica / Itens que não estão em ambos
