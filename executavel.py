import socketio

sio = socketio.Client()

def on_node_update(data):
    print(f"Node updated: {data}")

@sio.event
def connect():
    print("Connected to server")
    sio.on('node_updated', on_node_update)

def update_node():
    node_data = {"id": "node1", "title": "New Title"}
    sio.emit('update_node', node_data)

# Configura o cliente para se conectar ao servidor
sio.connect('http://localhost:5000')

# Simula a atualização de um nó
update_node()

# Mantém o cliente conectado
sio.wait()