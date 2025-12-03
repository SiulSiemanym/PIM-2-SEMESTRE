# servidor_api.py
from flask import Flask, request, jsonify
import sqlite3
import bcrypt
import os

# Caminho fixo do banco
CAMINHO_BANCO = r"C:\Users\AsRock\Desktop\PIM2SEMESTRE\dados\banco.db"

# Garante que a pasta exista
os.makedirs(os.path.dirname(CAMINHO_BANCO), exist_ok=True)

app = Flask(__name__)

def conectar():
    return sqlite3.connect(CAMINHO_BANCO)

# ---------- LOGIN ----------
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    usuario = data.get("usuario")
    senha = data.get("senha")

    conn = conectar()
    cur = conn.cursor()

    # Busca tanto em alunos quanto em professores
    cur.execute("""
        SELECT senha, nome FROM alunos WHERE usuario=?
        UNION
        SELECT senha, nome FROM professores WHERE usuario=?
    """, (usuario, usuario))
    resultado = cur.fetchone()
    conn.close()

    if resultado and bcrypt.checkpw(senha.encode(), resultado[0]):
        return jsonify({"status": "ok", "mensagem": f"Bem-vindo, {resultado[1]}!"})
    else:
        return jsonify({"status": "erro", "mensagem": "Usuário ou senha incorretos."})

# ---------- CRIAR USUÁRIO ----------
@app.route("/criar_usuario", methods=["POST"])
def criar_usuario():
    data = request.json
    nome = data.get("nome")
    usuario = data.get("usuario")
    senha = data.get("senha")
    tipo = data.get("tipo")  # "aluno" ou "professor"

    senha_hash = bcrypt.hashpw(senha.encode(), bcrypt.gensalt())

    conn = conectar()
    cur = conn.cursor()

    try:
        if tipo == "aluno":
            cur.execute("INSERT INTO alunos (nome, usuario, senha) VALUES (?, ?, ?)", (nome, usuario, senha_hash))
        elif tipo == "professor":
            cur.execute("INSERT INTO professores (nome, usuario, senha) VALUES (?, ?, ?)", (nome, usuario, senha_hash))
        else:
            return jsonify({"status": "erro", "mensagem": "Tipo de usuário inválido."})
        conn.commit()
        return jsonify({"status": "ok", "mensagem": f"{tipo.capitalize()} criado com sucesso!"})
    except sqlite3.IntegrityError:
        return jsonify({"status": "erro", "mensagem": "Usuário já existe."})
    finally:
        conn.close()

# ---------- ALTERAR SENHA ----------
@app.route("/alterar_senha", methods=["POST"])
def alterar_senha():
    data = request.json
    usuario = data.get("usuario")
    nova_senha = data.get("nova_senha")

    senha_hash = bcrypt.hashpw(nova_senha.encode(), bcrypt.gensalt())

    conn = conectar()
    cur = conn.cursor()
    cur.execute("UPDATE alunos SET senha=? WHERE usuario=?", (senha_hash, usuario))
    if cur.rowcount == 0:
        cur.execute("UPDATE professores SET senha=? WHERE usuario=?", (senha_hash, usuario))
    conn.commit()
    conn.close()

    return jsonify({"status": "ok", "mensagem": "Senha alterada com sucesso!"})

# ---------- EXCLUIR USUÁRIO ----------
@app.route("/excluir_usuario", methods=["POST"])
def excluir_usuario():
    data = request.json
    usuario = data.get("usuario")

    conn = conectar()
    cur = conn.cursor()
    cur.execute("DELETE FROM alunos WHERE usuario=?", (usuario,))
    if cur.rowcount == 0:
        cur.execute("DELETE FROM professores WHERE usuario=?", (usuario,))
    conn.commit()
    conn.close()

    return jsonify({"status": "ok", "mensagem": "Usuário excluído com sucesso!"})


if __name__ == "__main__":
    print(f"Servidor rodando e usando banco em:\n{CAMINHO_BANCO}")
    app.run(host="0.0.0.0", port=5000)
