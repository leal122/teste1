import sqlite3 as conector 
try:
    conexao = conector.connect("/.meu_banco.db")

    cursor = conexao.cursor()

    comando = '''CREATE TABLE Pessoa (
       cpf INTEGER NOT NULL,
       nome TEXT NOT NULL,
       nascimento DATE NOT NULL,
       oculos BOOLEAN NOT NULL,    
       PRIMARY KEY (cpf)'''

    cursor.execute()

    conexao.commit

except  conector.database() as err:
    print("Erro no banco de dados",err)

finally:
    cursor.close
    conexao.close