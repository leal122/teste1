class Profissional(Pessoa):
    def __init__(self, nome, sobrenome, cpf, salario):
        super().__init__(nome, sobrenome, cpf)
        self.profissão = profissão

    def imprimir(self)
        super().imprimir()
        print("\t e trabalha como ", self.profissão)

    from heranca import Profissional

p = Profissional("Pedro", "Silva", "123.456.789-00", 1000)
p.imprimir()


