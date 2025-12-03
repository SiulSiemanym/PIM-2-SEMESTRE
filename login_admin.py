# login_admin.py
import sqlite3
from banco import criar_banco, inserir_usuario, CAMINHO_BANCO
from exportarexcel import exportar_para_excel  # ✅ integração correta
import bcrypt

# ===================== AUTENTICAÇÃO DO ADMIN =====================
def autenticar_admin():
    """Autentica o admin localmente (não usa o banco)."""
    usuario = input("Usuário (admin): ").strip()
    senha = input("Senha: ").strip()
    if usuario == "admin" and senha == "123":
        return True
    print("❌ Credenciais inválidas.")
    return False


# ===================== FUNÇÕES AUXILIARES =====================
def listar_tabela(tabela):
    """Lista id, nome e usuario de uma tabela (alunos ou professores)."""
    conn = sqlite3.connect(CAMINHO_BANCO)
    cur = conn.cursor()
    cur.execute(f"SELECT id, nome, usuario FROM {tabela} ORDER BY id")
    rows = cur.fetchall()
    conn.close()

    if not rows:
        print(f"(nenhum registro em {tabela})")
        return

    print(f"\n--- {tabela.upper()} ---")
    for r in rows:
        print(f"ID: {r[0]:<3}  Nome: {r[1]:<20}  Usuário: {r[2]}")
    print("---------------\n")


def usuario_existe(tabela, usuario):
    """Verifica se um usuário existe na tabela."""
    conn = sqlite3.connect(CAMINHO_BANCO)
    cur = conn.cursor()
    cur.execute(f"SELECT 1 FROM {tabela} WHERE usuario=?", (usuario,))
    exists = cur.fetchone() is not None
    conn.close()
    return exists


# ===================== CRIAR NOVO USUÁRIO =====================
def criar_novo_usuario():
    """Cria um novo aluno ou professor."""
    tipo = ""
    while tipo.lower() not in ("aluno", "professor", "a", "p"):
        tipo = input("Tipo (aluno/professor) [a/p]: ").strip().lower()
        if tipo == "a":
            tipo = "aluno"
        elif tipo == "p":
            tipo = "professor"

    nome = input("Nome completo: ").strip()
    usuario = input("Nome de usuário (login): ").strip()
    senha = input("Senha para o usuário: ").strip()

    tabela = "alunos" if tipo == "aluno" else "professores"
    if usuario_existe(tabela, usuario):
        print(f"Erro: usuário '{usuario}' já existe na tabela {tabela}. Escolha outro.\n")
        return

    inserir_usuario(nome, usuario, senha, tipo=tipo)
    print(f"✅ {tipo.capitalize()} '{nome}' (usuário: {usuario}) criado com sucesso!\n")


# ===================== ALTERAR SENHA =====================
def alterar_senha():
    """Permite mudar a senha de um usuário existente."""
    tipo = ""
    while tipo.lower() not in ("aluno", "professor", "a", "p"):
        tipo = input("Tipo do usuário (aluno/professor) [a/p]: ").strip().lower()
        if tipo == "a":
            tipo = "aluno"
        elif tipo == "p":
            tipo = "professor"

    usuario = input("Usuário a alterar: ").strip()
    nova_senha = input("Nova senha: ").strip()

    tabela = "alunos" if tipo == "aluno" else "professores"

    if not usuario_existe(tabela, usuario):
        print(f"❌ Usuário '{usuario}' não encontrado em {tabela}.")
        return

    nova_hash = bcrypt.hashpw(nova_senha.encode(), bcrypt.gensalt())

    conn = sqlite3.connect(CAMINHO_BANCO)
    cur = conn.cursor()
    cur.execute(f"UPDATE {tabela} SET senha=? WHERE usuario=?", (nova_hash, usuario))
    conn.commit()
    conn.close()

    print(f"✅ Senha do usuário '{usuario}' atualizada com sucesso!\n")


# ===================== EXCLUIR USUÁRIO =====================
def excluir_usuario():
    """Remove um aluno ou professor do banco."""
    tipo = ""
    while tipo.lower() not in ("aluno", "professor", "a", "p"):
        tipo = input("Tipo do usuário (aluno/professor) [a/p]: ").strip().lower()
        if tipo == "a":
            tipo = "aluno"
        elif tipo == "p":
            tipo = "professor"

    usuario = input("Usuário a excluir: ").strip()
    tabela = "alunos" if tipo == "aluno" else "professores"

    if not usuario_existe(tabela, usuario):
        print(f"❌ Usuário '{usuario}' não encontrado em {tabela}.")
        return

    confirmar = input(f"Tem certeza que deseja excluir '{usuario}' ({tabela})? (s/n): ").strip().lower()
    if confirmar != "s":
        print("Operação cancelada.")
        return

    conn = sqlite3.connect(CAMINHO_BANCO)
    cur = conn.cursor()
    cur.execute(f"DELETE FROM {tabela} WHERE usuario=?", (usuario,))
    conn.commit()
    conn.close()

    print(f"✅ Usuário '{usuario}' removido com sucesso!\n")


# ===================== MENU PRINCIPAL =====================
def menu():
    print("\n=== Painel Admin ===")
    print("1 - Criar novo usuário (aluno/professor)")
    print("2 - Listar alunos")
    print("3 - Listar professores")
    print("4 - Exportar para o Excel")
    print("5 - Alterar senha de usuário")
    print("6 - Excluir usuário")
    print("7 - Sair")
    return input("Escolha uma opção: ").strip()


# ===================== MAIN =====================
def main():
    criar_banco()
    print("Faça login como admin (usuário: admin | senha: 123)")
    if not autenticar_admin():
        return

    while True:
        escolha = menu()
        if escolha == "1":
            criar_novo_usuario()
        elif escolha == "2":
            listar_tabela("alunos")
        elif escolha == "3":
            listar_tabela("professores")
        elif escolha == "4":
            exportar_para_excel()
        elif escolha == "5":
            alterar_senha()
        elif escolha == "6":
            excluir_usuario()
        elif escolha == "7":
            print("Saindo... até mais 👋")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
