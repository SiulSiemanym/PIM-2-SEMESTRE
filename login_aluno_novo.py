import customtkinter as ctk
from banco import (
    configurar_banco_inicial,
    autenticar,
    obter_notas
)

# ===================== CONFIGURAÇÕES DE TEMA =====================
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

COR_FUNDO = "#FFFFFF"
COR_AZUL = "#0D47A1"
COR_TEXTO = "#000000"

# ===================== FUNÇÕES =====================
def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()
    dados = autenticar(usuario, senha)

    if dados:
        resultado_login.configure(text="Login feito com sucesso!", text_color="green")
        app.destroy()
        tela_inicial(dados)
    else:
        resultado_login.configure(text="Usuário ou senha incorretos!", text_color="red")


def mostrar_senhas():
    if campo_senha.cget("show") == "*":
        campo_senha.configure(show="")
    else:
        campo_senha.configure(show="*")


def limpar_frame_conteudo(janela):
    for widget in janela.winfo_children():
        if isinstance(widget, ctk.CTkFrame) and widget != janela.sidebar:
            widget.destroy()


# ===================== TELAS DO ALUNO =====================
def tela_notas(janela, usuario):
    limpar_frame_conteudo(janela)
    frame = ctk.CTkFrame(janela, fg_color=COR_FUNDO)
    frame.pack(fill="both", expand=True)

    titulo = ctk.CTkLabel(frame, text="Minhas Notas", font=("Arial", 20, "bold"), text_color=COR_TEXTO)
    titulo.pack(pady=20)

    materias = {
        "Algoritmos": (8.5, 7.0, 9.0),
        "Banco de Dados": (6.0, 7.5, 8.0),
        "Engenharia de Software": (7.0, 8.0, 8.5),
        "Matemática Discreta": (9.0, 8.5, 9.5),
        "Programação": (8.0, 7.5, 9.0)
    }

    tabela = ctk.CTkFrame(frame, fg_color="#E3F2FD")
    tabela.pack(pady=10, padx=40, fill="x")

    headers = ["Matéria", "NP1", "NP2", "PIM", "Média", "Situação"]
    for i, h in enumerate(headers):
        ctk.CTkLabel(tabela, text=h, text_color=COR_TEXTO, font=("Arial", 13, "bold")).grid(row=0, column=i, padx=15, pady=10)

    for linha, (materia, (np1, np2, pim)) in enumerate(materias.items(), start=1):
        media = round((np1 + np2 + pim) / 3, 1)
        situacao = "Aprovado" if media >= 7 else "Reprovado"
        cor_sit = "green" if situacao == "Aprovado" else "red"

        ctk.CTkLabel(tabela, text=materia, text_color=COR_TEXTO, font=("Arial", 12)).grid(row=linha, column=0, padx=15, pady=8)
        ctk.CTkLabel(tabela, text=f"{np1:.1f}", text_color=COR_TEXTO).grid(row=linha, column=1)
        ctk.CTkLabel(tabela, text=f"{np2:.1f}", text_color=COR_TEXTO).grid(row=linha, column=2)
        ctk.CTkLabel(tabela, text=f"{pim:.1f}", text_color=COR_TEXTO).grid(row=linha, column=3)
        ctk.CTkLabel(tabela, text=f"{media:.1f}", text_color=COR_TEXTO, font=("Arial", 12, "bold")).grid(row=linha, column=4)
        ctk.CTkLabel(tabela, text=situacao, text_color=cor_sit, font=("Arial", 12, "bold")).grid(row=linha, column=5)


def tela_turmas(janela, usuario):
    limpar_frame_conteudo(janela)
    frame = ctk.CTkFrame(janela, fg_color=COR_FUNDO)
    frame.pack(fill="both", expand=True)

    titulo = ctk.CTkLabel(frame, text="Minha Turma", font=("Arial", 20, "bold"), text_color=COR_TEXTO)
    titulo.pack(pady=20)

    curso = "Análise e Desenvolvimento de Sistemas"
    turma = "Turma P"

    info = ctk.CTkLabel(frame, text=f"Curso: {curso}\nTurma: {turma}", font=("Arial", 14), text_color=COR_TEXTO)
    info.pack(pady=10)

    # Título à esquerda
    titulo_disc = ctk.CTkLabel(frame, text="Disciplinas:", font=("Arial", 16, "bold"), text_color=COR_TEXTO)
    titulo_disc.pack(anchor="w", padx=60, pady=5)

    # Fundo azul para disciplinas
    tabela_materias = ctk.CTkFrame(frame, fg_color="#E3F2FD")
    tabela_materias.pack(pady=5, padx=50, fill="x")

    materias = ["Algoritmos", "Banco de Dados", "Engenharia de Software", "Matemática Discreta", "Programação"]
    for m in materias:
        ctk.CTkLabel(tabela_materias, text=f"• {m}", text_color=COR_TEXTO, font=("Arial", 13)).pack(anchor="w", padx=20, pady=3)

    # Botões adicionais
    botoes_frame = ctk.CTkFrame(frame, fg_color=COR_FUNDO)
    botoes_frame.pack(pady=20)

    btn_conteudo = ctk.CTkButton(botoes_frame, text="Conteúdo das Matérias", fg_color=COR_AZUL, text_color="#FFFFFF", width=200)
    btn_conteudo.grid(row=0, column=0, padx=10)

    btn_licoes = ctk.CTkButton(botoes_frame, text="Lições das Matérias", fg_color=COR_AZUL, text_color="#FFFFFF", width=200)
    btn_licoes.grid(row=0, column=1, padx=10)


def tela_chat(janela, usuario):
    limpar_frame_conteudo(janela)
    frame = ctk.CTkFrame(janela, fg_color=COR_FUNDO)
    frame.pack(fill="both", expand=True)

    titulo = ctk.CTkLabel(frame, text="Chat com o Professor", font=("Arial", 20, "bold"), text_color=COR_TEXTO)
    titulo.pack(pady=20)

    chat_box = ctk.CTkTextbox(frame, width=800, height=350, fg_color="#F5F5F5", text_color=COR_TEXTO)
    chat_box.pack(pady=10)

    entrada_frame = ctk.CTkFrame(frame, fg_color=COR_FUNDO)
    entrada_frame.pack(pady=10)

    entrada = ctk.CTkEntry(entrada_frame, width=600, placeholder_text="Digite sua mensagem...", text_color=COR_TEXTO)
    entrada.grid(row=0, column=0, padx=10)

    enviar = ctk.CTkButton(entrada_frame, text="Enviar", fg_color=COR_AZUL, text_color="#FFFFFF", width=100)
    enviar.grid(row=0, column=1, padx=10)


def tela_biblioteca(janela, usuario):
    limpar_frame_conteudo(janela)
    frame = ctk.CTkFrame(janela, fg_color=COR_FUNDO)
    frame.pack(fill="both", expand=True)

    titulo = ctk.CTkLabel(frame, text="Biblioteca", font=("Arial", 20, "bold"), text_color=COR_TEXTO)
    titulo.pack(pady=20)

    botoes_frame = ctk.CTkFrame(frame, fg_color=COR_FUNDO)
    botoes_frame.pack(pady=10)

    btn_pegar = ctk.CTkButton(botoes_frame, text="Pegar Livro", fg_color=COR_AZUL, text_color="#FFFFFF", width=150)
    btn_pegar.grid(row=0, column=0, padx=10)

    btn_devolver = ctk.CTkButton(botoes_frame, text="Devolver Livro", fg_color=COR_AZUL, text_color="#FFFFFF", width=150)
    btn_devolver.grid(row=0, column=1, padx=10)

    # Título à esquerda
    titulo_lista = ctk.CTkLabel(frame, text="Livros Pegos:", font=("Arial", 16, "bold"), text_color=COR_TEXTO)
    titulo_lista.pack(anchor="w", padx=60, pady=20)

    # Fundo azul exemplo (sem itens)
    tabela_livros = ctk.CTkFrame(frame, fg_color="#E3F2FD", height=100)
    tabela_livros.pack(padx=50, fill="x")


# ===================== TELA PRINCIPAL =====================
def tela_inicial(usuario):
    janela = ctk.CTk()
    janela.title("Painel do Aluno")
    janela.geometry("900x600")
    janela.resizable(False, False)
    janela.configure(fg_color=COR_FUNDO)

    sidebar = ctk.CTkFrame(janela, width=200, fg_color=COR_AZUL)
    sidebar.pack(side="left", fill="y")
    janela.sidebar = sidebar

    titulo = ctk.CTkLabel(sidebar, text=f"{usuario['nome']}", font=("Arial", 18, "bold"), text_color="#FFFFFF")
    titulo.pack(pady=40)

    btn_notas = ctk.CTkButton(sidebar, text="Notas", fg_color="#1565C0", text_color="#FFFFFF",
                              hover_color="#1976D2", command=lambda: tela_notas(janela, usuario))
    btn_notas.pack(pady=10, fill="x", padx=20)

    btn_turmas = ctk.CTkButton(sidebar, text="Turma", fg_color="#1565C0", text_color="#FFFFFF",
                               hover_color="#1976D2", command=lambda: tela_turmas(janela, usuario))
    btn_turmas.pack(pady=10, fill="x", padx=20)

    btn_chat = ctk.CTkButton(sidebar, text="Chat", fg_color="#1565C0", text_color="#FFFFFF",
                             hover_color="#1976D2", command=lambda: tela_chat(janela, usuario))
    btn_chat.pack(pady=10, fill="x", padx=20)

    btn_biblioteca = ctk.CTkButton(sidebar, text="Biblioteca", fg_color="#1565C0", text_color="#FFFFFF",
                                   hover_color="#1976D2", command=lambda: tela_biblioteca(janela, usuario))
    btn_biblioteca.pack(pady=10, fill="x", padx=20)

    btn_sair = ctk.CTkButton(sidebar, text="Sair", fg_color="#B71C1C", text_color="#FFFFFF",
                             hover_color="#C62828", command=janela.destroy)
    btn_sair.pack(side="bottom", pady=20, fill="x", padx=20)

    tela_turmas(janela, usuario)
    janela.mainloop()


# ===================== LOGIN =====================
app = ctk.CTk()
app.title("Sistema de Login")
app.geometry("320x320")
app.resizable(False, False)
app.configure(fg_color=COR_FUNDO)

texto_usuario = ctk.CTkLabel(app, text="Usuário:", text_color=COR_TEXTO)
texto_usuario.pack(pady=5)
campo_usuario = ctk.CTkEntry(app, placeholder_text="Digite o usuário", text_color=COR_TEXTO)
campo_usuario.pack()

texto_senha = ctk.CTkLabel(app, text="Senha:", text_color=COR_TEXTO)
texto_senha.pack(pady=5)
campo_senha = ctk.CTkEntry(app, placeholder_text="Digite a senha", show="*", text_color=COR_TEXTO)
campo_senha.pack()

mostrar_senha = ctk.CTkSwitch(app, text="Mostrar senha", command=mostrar_senhas, text_color=COR_TEXTO)
mostrar_senha.pack(pady=5)

campo_botao = ctk.CTkButton(app, text="Login", command=validar_login, fg_color=COR_AZUL, text_color="#FFFFFF")
campo_botao.pack(pady=15)

botao_lembrar = ctk.CTkCheckBox(app, text="Salvar informações do usuário?", text_color=COR_TEXTO)
botao_lembrar.pack()

resultado_login = ctk.CTkLabel(app, text="", text_color=COR_TEXTO)
resultado_login.pack()

configurar_banco_inicial()
app.mainloop()
