import sqlite3
import os
from openpyxl import Workbook
from banco import CAMINHO_BANCO, CAMINHO_PASTA

def exportar_para_excel():
    # Garante que o banco existe
    if not os.path.exists(CAMINHO_BANCO):
        print("❌ Banco de dados não encontrado. Execute o sistema de login primeiro.")
        return

    # Conexão com o banco
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    # Cria planilha Excel
    wb = Workbook()

    # ===================== ABA ALUNOS =====================
    ws_alunos = wb.active
    ws_alunos.title = "Alunos"
    ws_alunos.append(["ID", "Nome", "Usuário"])
    cursor.execute("SELECT id, nome, usuario FROM alunos")
    for linha in cursor.fetchall():
        ws_alunos.append(linha)

    # ===================== ABA PROFESSORES =====================
    ws_prof = wb.create_sheet("Professores")
    ws_prof.append(["ID", "Nome", "Usuário"])
    cursor.execute("SELECT id, nome, usuario FROM professores")
    for linha in cursor.fetchall():
        ws_prof.append(linha)

    # ===================== ABA NOTAS =====================
    ws_notas = wb.create_sheet("Notas")
    ws_notas.append(["Aluno", "NP1", "NP2", "PIM", "Média", "Situação"])
    cursor.execute("""
        SELECT a.nome, n.np1, n.np2, n.pim
        FROM notas n
        JOIN alunos a ON a.id = n.aluno_id
    """)
    for nome, np1, np2, pim in cursor.fetchall():
        media = round((np1 + np2 + pim) / 3, 1)
        situacao = "Aprovado" if media >= 7 else "Reprovado"
        ws_notas.append([nome, np1, np2, pim, media, situacao])

    # Salva arquivo na pasta /dados
    caminho_excel = os.path.join(CAMINHO_PASTA, "dados_completos.xlsx")
    wb.save(caminho_excel)

    conexao.close()
    print(f"✅ Dados exportados com sucesso para:\n{caminho_excel}")

if __name__ == "__main__":
    exportar_para_excel()
