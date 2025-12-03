import sqlite3
import bcrypt
import os
import csv

# Caminho da pasta e do banco
CAMINHO_PASTA = os.path.join(os.path.dirname(__file__), "dados")
CAMINHO_BANCO = os.path.join(CAMINHO_PASTA, "banco.db")

# Garante que a pasta exista
os.makedirs(CAMINHO_PASTA, exist_ok=True)


# ===================== CRIAR BANCO =====================
def criar_banco():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    # ---- Tabela de alunos ----
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alunos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            usuario TEXT UNIQUE NOT NULL,
            senha BLOB NOT NULL
        )
    """)

    # ---- Tabela de professores ----
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS professores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            usuario TEXT UNIQUE NOT NULL,
            senha BLOB NOT NULL
        )
    """)

    # ---- Tabela de notas ----
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            aluno_id INTEGER NOT NULL,
            np1 REAL,
            np2 REAL,
            pim REAL,
            FOREIGN KEY(aluno_id) REFERENCES alunos(id)
        )
    """)

    conexao.commit()
    conexao.close()
    


# ===================== INSERIR ALUNO =====================
def inserir_aluno(nome, usuario, senha):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    senha_hash = bcrypt.hashpw(senha.encode(), bcrypt.gensalt())

    try:
        cursor.execute("INSERT INTO alunos (nome, usuario, senha) VALUES (?, ?, ?)",
                       (nome, usuario, senha_hash))
        conexao.commit()
    except sqlite3.IntegrityError:
        print(f"Usuário aluno '{usuario}' já existe.")
    conexao.close()


# ===================== INSERIR PROFESSOR =====================
def inserir_professor(nome, usuario, senha):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    senha_hash = bcrypt.hashpw(senha.encode(), bcrypt.gensalt())

    try:
        cursor.execute("INSERT INTO professores (nome, usuario, senha) VALUES (?, ?, ?)",
                       (nome, usuario, senha_hash))
        conexao.commit()
    except sqlite3.IntegrityError:
        print(f"Usuário professor '{usuario}' já existe.")
    conexao.close()


# ===================== INSERIR USUÁRIO (GENÉRICO) =====================
def inserir_usuario(nome, usuario, senha, tipo="aluno"):
    """Insere usuário genérico: tipo pode ser 'aluno' ou 'professor'"""
    if tipo.lower() == "professor":
        inserir_professor(nome, usuario, senha)
    else:
        inserir_aluno(nome, usuario, senha)


# ===================== AUTENTICAÇÃO =====================
def autenticar(usuario, senha):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    # Primeiro tenta autenticar como aluno
    cursor.execute("SELECT id, nome, senha FROM alunos WHERE usuario=?", (usuario,))
    aluno = cursor.fetchone()
    if aluno and bcrypt.checkpw(senha.encode(), aluno[2]):
        conexao.close()
        return {"id": aluno[0], "nome": aluno[1], "tipo": "aluno"}

    # Depois tenta autenticar como professor
    cursor.execute("SELECT id, nome, senha FROM professores WHERE usuario=?", (usuario,))
    prof = cursor.fetchone()
    conexao.close()

    if prof and bcrypt.checkpw(senha.encode(), prof[2]):
        return {"id": prof[0], "nome": prof[1], "tipo": "professor"}

    return None


# ===================== NOTAS =====================
def obter_notas(aluno_id):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("SELECT np1, np2, pim FROM notas WHERE aluno_id=?", (aluno_id,))
    notas = cursor.fetchone()
    conexao.close()
    return notas if notas else (0, 0, 0)


def atualizar_notas(usuario_aluno, np1, np2, pim):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("""
        UPDATE notas
        SET np1=?, np2=?, pim=?
        WHERE aluno_id=(SELECT id FROM alunos WHERE usuario=?)
    """, (np1, np2, pim, usuario_aluno))
    conexao.commit()
    conexao.close()


# ===================== EXPORTAR PARA CSV =====================
def exportar_csv():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    caminho_csv_alunos = os.path.join(CAMINHO_PASTA, "alunos.csv")
    caminho_csv_professores = os.path.join(CAMINHO_PASTA, "professores.csv")

    # Exportar alunos
    cursor.execute("SELECT id, nome, usuario FROM alunos")
    alunos = cursor.fetchall()
    with open(caminho_csv_alunos, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(["ID", "Nome", "Usuário"])
        escritor.writerows(alunos)

    # Exportar professores
    cursor.execute("SELECT id, nome, usuario FROM professores")
    professores = cursor.fetchall()
    with open(caminho_csv_professores, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(["ID", "Nome", "Usuário"])
        escritor.writerows(professores)

    conexao.close()
    print(f"Arquivos exportados para:\n{caminho_csv_alunos}\n{caminho_csv_professores}")



# ===================== CONFIGURAÇÃO INICIAL DO BANCO =====================
def configurar_banco_inicial():
    """Cria o banco e insere exemplos iniciais se não existirem."""
    criar_banco()

    # Inserir professor e aluno de exemplo
    inserir_professor("Annie", "prof", "1234")
    inserir_aluno("Moisés", "aluno", "1234")

    # Criar notas iniciais se não existirem
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM notas WHERE aluno_id = (SELECT id FROM alunos WHERE usuario='aluno')")
    if not cursor.fetchone():
        cursor.execute("""
            INSERT INTO notas (aluno_id, np1, np2, pim)
            VALUES ((SELECT id FROM alunos WHERE usuario='aluno'), 7, 6, 8)
        """)
        conexao.commit()
    conexao.close()



# ===================== EXECUÇÃO DIRETA =====================
if __name__ == "__main__":
    criar_banco()
    print("Banco de dados criado e exemplos inseridos com sucesso!")
