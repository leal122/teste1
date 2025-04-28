class salario:
    def __init__(self, base, bonus):
        self.base = base
        self.bonus = bonus
    def salario_anual(self):
        return (self.base *12) + self.bonus
    
class funcionario:
    def __init__(self, nome, idade, salario_agregado):
        self.nome = nome
        self.idade = idade
        self.salario_agregado = salario 

    def salario_total(self):
        return self.salario_agregado.salario_anual()
    
Salario = salario(100, 50)
emp = funcionario("Patryck", 28, salario)

print(emp.salario_total())
    
    
    










