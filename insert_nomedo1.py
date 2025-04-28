import sqlite3 as conector 
from modelo import Pessoa 

conexao = conector.connect("meu_banco.db")

cursor = conexao.cursor()

pessoa = Pessoa(1000000, "Fabricio", "2010-10-12", True)

comando = '''INSERT INTO Pessoa(cpf, nome, nascimento, oculos)
            VALUES (:cpf,:nome,:nascimento,:oculos);'''

cursor.execute(comando,{"cpf":pessoa.cpf,
                        "nome":pessoa.nome,
                        "nascimento":pessoa.nascimento,
                        "oculos":pessoa.usa_oculos})
             
conexao.commit()

cursor.close()
conexao.close()