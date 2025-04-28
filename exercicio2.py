from Flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# Inicializa o banco de dados
def init_db():
    with sqlite3.connect('aristoteles.db') as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS conceitos (
                id TEXT PRIMARY KEY,
                descricao TEXT
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS relacoes (
                de TEXT,
                para TEXT,
                tipo TEXT,
                FOREIGN KEY(de) REFERENCES conceitos(id),
                FOREIGN KEY(para) REFERENCES conceitos(id)
            )
        ''')

init_db()

# Funções de banco de dados
def query_db(query, args=(), one=False):
    with sqlite3.connect('aristoteles.db') as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute(query, args)
        rv = cursor.fetchall()
        return (rv[0] if rv else None) if one else rv

@app.route('/adicionar_conceito', methods=['POST'])
def adicionar_conceito():
    data = request.json
    id = data.get('id')
    descricao = data.get('descricao')
    query_db('INSERT INTO conceitos (id, descricao) VALUES (?, ?)', [id, descricao])
    return jsonify({'status': 'Conceito adicionado'}), 200

@app.route('/adicionar_relacao', methods=['POST'])
def adicionar_relacao():
    data = request.json
    de = data.get('de')
    para = data.get('para')
    tipo = data.get('tipo')
    query_db('INSERT INTO relacoes (de, para, tipo) VALUES (?, ?, ?)', [de, para, tipo])
    return jsonify({'status': 'Relação adicionada'}), 200

@app.route('/conceitos', methods=['GET'])
def conceitos():
    result = query_db('SELECT * FROM conceitos')
    return jsonify([dict(row) for row in result]), 200

@app.route('/conceito/<id>', methods=['GET'])
def conceito(id):
    result = query_db('SELECT * FROM conceitos WHERE id = ?', [id], one=True)
    if result:
        return jsonify(dict(result)), 200
    return jsonify({'error': 'Conceito não encontrado'}), 404

@app.route('/relacoes', methods=['GET'])
def relacoes():
    result = query_db('SELECT * FROM relacoes')
    return jsonify([dict(row) for row in result]), 200

@app.route('/relacao', methods=['GET'])
def relacao():
    de = request.args.get('de')
    para = request.args.get('para')
    result = query_db('SELECT * FROM relacoes WHERE de = ? AND para = ?', [de, para], one=True)
    if result:
        return jsonify(dict(result)), 200
    return jsonify({'error': 'Relação não encontrada'}), 404

@app.route('/atualizar_conceito/<id>', methods=['PUT'])
def atualizar_conceito(id):
    data = request.json
    descricao = data.get('descricao')
    query_db('UPDATE conceitos SET descricao = ? WHERE id = ?', [descricao, id])
    return jsonify({'status': 'Conceito atualizado'}), 200

@app.route('/remover_conceito/<id>', methods=['DELETE'])
def remover_conceito(id):
    query_db('DELETE FROM conceitos WHERE id = ?', [id])
    query_db('DELETE FROM relacoes WHERE de = ? OR para = ?', [id, id])
    return jsonify({'status': 'Conceito removido'}), 200

if __name__ == '__main__':
    app.run(debug=True)