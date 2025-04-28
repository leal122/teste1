import sqlite3 as conector 

conexao = conector.connect("/.meu_banco.db")

cursor = conexao.cursor()


comando1 = '''DROP TABLE Veiculo'''

comando1.execute()



comando2 = '''CREATE TABLE Veiculo 
    placa CHARACTER(7) NOT NULL,
    ano INTEGER NOT NULL,
    cor TEXT NOT NULL,
    motor REAL NOT NULL,
    proprietario INTEGER NOT NULL,
    marca INTEGER NOT NULL,
    PRIMARY KEY (placa),
    FOREIGN KEY(proprietario) REFERENCES Pessoa(cpf),
    FOREIGN KEY(marca) REFERENCES Marca(id)
     );'''

comando2.execute()

conexao.commit()

cursor.close()
conexao.close()