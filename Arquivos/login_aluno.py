import customtkinter as ctk
from banco import (
    configurar_banco_inicial,
    autenticar,
    obter_notas
)

# ===================== CONFIGURAÇÕES =====================
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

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


# ===================== TELA PRINCIPAL =====================
def tela_inicial(usuario):
    janela = ctk.CTk()
    janela.title("Tela Inicial")
    janela.geometry("500x400")
    janela.resizable(False, False)

    if usuario["tipo"] == "professor":
        txt = ctk.CTkLabel(janela, text=f"Bem-vindo, Prof. {usuario['nome']}!", font=("Arial", 16, "bold"))
        txt.pack(pady=20)
    else:
        txt = ctk.CTkLabel(janela, text=f"Bem-vindo, {usuario['nome']}!", font=("Arial", 16, "bold"))
        txt.pack(pady=20)

        np1, np2, pim = obter_notas(usuario["id"])
        media = (np1 + np2 + pim) / 3
        resultado = "Aprovado" if media >= 7 else "Reprovado"

        canvas = ctk.CTkCanvas(janela, width=350, height=100, bg="#333333", highlightthickness=0)
        canvas.pack(pady=10)
        canvas.create_text(100, 20, text=f"NP1: {np1} | NP2: {np2} | PIM: {pim}", fill="white", font=("Arial", 12))
        canvas.create_text(
            175, 50,
            text=f"Média: {media:.1f} - {resultado}",
            fill="green" if resultado == "Aprovado" else "red",
            font=("Arial", 14, "bold")
        )

    janela.mainloop()


# ===================== INTERFACE DE LOGIN =====================
app = ctk.CTk()
app.title("Sistema de Login")
app.geometry("320x320")
app.resizable(False, False)

texto_usuario = ctk.CTkLabel(app, text="Usuário:")
texto_usuario.pack(pady=5)
campo_usuario = ctk.CTkEntry(app, placeholder_text="Digite o usuário")
campo_usuario.pack()

texto_senha = ctk.CTkLabel(app, text="Senha:")
texto_senha.pack(pady=5)
campo_senha = ctk.CTkEntry(app, placeholder_text="Digite a senha", show="*")
campo_senha.pack()

mostrar_senha = ctk.CTkSwitch(app, text="Mostrar senha", command=mostrar_senhas)
mostrar_senha.pack(pady=5)

campo_botao = ctk.CTkButton(app, text="Login", command=validar_login)
campo_botao.pack(pady=15)

botao_lembrar = ctk.CTkCheckBox(app, text="Salvar informações do usuário?")
botao_lembrar.pack()

resultado_login = ctk.CTkLabel(app, text="")
resultado_login.pack()

# ===================== CONFIGURAÇÃO DO BANCO =====================
configurar_banco_inicial()

app.mainloop()
