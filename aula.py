import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import hashlib
import time
import qrcode
import os
import random
import uuid

# Dicionário para armazenar os dados dos dispositivos
dados_autenticados = {}

# Função para gerar um ID único baseado no timestamp e um valor aleatório
def gerar_id_unico():
    timestamp = int(time.time() * 1000)  # Tempo atual em milissegundos
    random_int = random.randint(1000, 9999)
    unique_string = f"{timestamp}{random_int}{uuid.uuid4()}"
    id_unico = hashlib.sha256(unique_string.encode()).hexdigest()
    return id_unico

# Função para gerar um hash com base no ID, senha e um salt
def gerar_hash(id_unico, senha, salt='segredo_salt'):
    data_to_hash = id_unico + senha + salt
    hash_final = hashlib.sha256(data_to_hash.encode()).hexdigest()
    return hash_final

# Função para gerar um hash único com expiração e senha
def gerar_hash_unico(id_unico, senha, tempo_expiracao=300):
    timestamp_atual = int(time.time())
    timestamp_expiracao = timestamp_atual + tempo_expiracao
    string_para_hash = f"{id_unico}{senha}{timestamp_expiracao}"
    hash_unico = hashlib.sha256(string_para_hash.encode()).hexdigest()
    return hash_unico, timestamp_expiracao

# Função para gerar QR Code com o hash e senha
def gerar_qr_code(dados, senha):
    dados_com_senha = f"{dados}:{senha}"
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=8,
        border=4,
    )
    qr.add_data(dados_com_senha)
    qr.make(fit=True)
    img = qr.make_image(fill='black', back_color='white')
    
    # Salva a imagem do QR code
    img.save("qr_code.png")
    # Atualiza a interface para mostrar o QR code
    mostrar_qr_code("qr_code.png")

def mostrar_qr_code(caminho):
    # Tenta abrir e mostrar o QR code gerado
    try:
        img = Image.open(caminho)
        img.thumbnail((200, 200))  # Reduz o tamanho da imagem
        img_tk = ImageTk.PhotoImage(img)
        
        # Exibe a imagem na interface
        label_qr_code.config(image=img_tk)
        label_qr_code.image = img_tk  # Manter uma referência
    except Exception as e:
        messagebox.showerror("Erro", f"Não foi possível mostrar o QR Code.\n{e}")

# Função de registro
def registrar():
    codigo_seguranca = entry_codigo.get()
    senha = entry_senha.get()
    
    if not codigo_seguranca or not senha:
        messagebox.showwarning("Campo vazio", "Por favor, preencha todos os campos.")
        return
    
    id_unico = gerar_id_unico()
    hash_gerado = gerar_hash(id_unico, senha)
    hash_unico, timestamp_expiracao = gerar_hash_unico(id_unico, senha)
    
    dados_autenticados[id_unico] = {
        "codigo_seguranca": codigo_seguranca,
        "senha": senha,
        "hash_gerado": hash_gerado,
        "hash_unico": hash_unico,
        "timestamp_expiracao": timestamp_expiracao
    }
    gerar_qr_code(hash_unico, senha)
    messagebox.showinfo("Sucesso", f"Dispositivo registrado com sucesso.\nID do Dispositivo: {id_unico}")
    # Exibe o ID na interface
    label_id_dispositivo.config(text=f"ID do Dispositivo: {id_unico}")

# Função de autenticação
def autenticar():
    id_dispositivo = entry_id_aut.get()
    senha = entry_senha_aut.get()
    
    if id_dispositivo not in dados_autenticados:
        messagebox.showerror("Erro", "Dispositivo não registrado.")
        return
    
    dados_registrados = dados_autenticados[id_dispositivo]
    
    # Verifica se a senha está correta
    if dados_registrados["senha"] != senha:
        messagebox.showerror("Erro", "Senha incorreta.")
        return
    
    # Verifica a expiração do hash
    if time.time() > dados_registrados["timestamp_expiracao"]:
        messagebox.showerror("Erro", "Hash expirado.")
        return
    
    messagebox.showinfo("Sucesso", "Autenticação bem-sucedida.")

# Criação da janela principal
root = tk.Tk()
root.title("Sistema de Autenticação com QR Code")

# Tela de registro
frame_registro = tk.Frame(root)
frame_registro.pack(pady=10)

tk.Label(frame_registro, text="Registro do Dispositivo", font=('Arial', 14)).grid(row=0, columnspan=2, pady=10)

tk.Label(frame_registro, text="Código de Segurança").grid(row=1, column=0)
entry_codigo = tk.Entry(frame_registro)
entry_codigo.grid(row=1, column=1)

tk.Label(frame_registro, text="Senha").grid(row=2, column=0)
entry_senha = tk.Entry(frame_registro, show="*")
entry_senha.grid(row=2, column=1)

btn_registrar = tk.Button(frame_registro, text="Registrar", command=registrar)
btn_registrar.grid(row=3, columnspan=2, pady=10)

label_id_dispositivo = tk.Label(frame_registro, text="")
label_id_dispositivo.grid(row=4, columnspan=2)

# Exibição do QR Code
label_qr_code = tk.Label(frame_registro)
label_qr_code.grid(row=5, columnspan=2, pady=10)

# Linha separadora
separator = tk.Frame(root, height=2, bd=1, relief=tk.SUNKEN)
separator.pack(fill="x", padx=5, pady=10)

# Tela de autenticação
frame_autenticacao = tk.Frame(root)
frame_autenticacao.pack(pady=10)

tk.Label(frame_autenticacao, text="Autenticação do Dispositivo", font=('Arial', 14)).grid(row=0, columnspan=2, pady=10)

tk.Label(frame_autenticacao, text="ID do Dispositivo").grid(row=1, column=0)
entry_id_aut = tk.Entry(frame_autenticacao)
entry_id_aut.grid(row=1, column=1)

tk.Label(frame_autenticacao, text="Senha").grid(row=2, column=0)
entry_senha_aut = tk.Entry(frame_autenticacao, show="*")
entry_senha_aut.grid(row=2, column=1)

btn_autenticar = tk.Button(frame_autenticacao, text="Autenticar", command=autenticar)
btn_autenticar.grid(row=3, columnspan=2, pady=10)

root.mainloop()
