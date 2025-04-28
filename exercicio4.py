import sqlite3 as conector 

conexao = conector.connect('.meu/banco.db')

cursor = conexao.cursor()

comando1 = '''CREATE TABLE IF NOT EXISTS Pessoas (
                id CHAR(2) NOT NULL 
                nomes VARCHAR NOT NULL 
                idade SMALLINT NOT NULL
                PRIMARY KEY (id)
                FOREIGH KEY (nomes)
                );'''

cursor.execute(comando1)

conexao.commit()

cursor.close()
conexao.close()