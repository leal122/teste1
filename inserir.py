import sqlite3 as conector

conexao = conector.connect('./meu_banco.db')

cursor = conexao.cursor()

comando = '''INSERT INTO Pessoa (cpf, nome, nascimento, oculos)
    VALUES (12344334, "João", "1123-10-22", 1 );  '''

cursor.execute(comando)

conexao.commit()

cursor.close()
conexao.close()