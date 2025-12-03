import customtkinter as ctk
import requests
API_URL = "http://192.168.0.213:5000"

# ===================== CONFIGURAÇÕES =====================
ctk.set_appearance_mode("blue")
ctk.set_default_color_theme("blue")

# ===================== FUNÇÕES =====================
def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()

    try:
        # Envia os dados de login para o servidor via POST
        response = requests.post(f"{API_URL}/login", json={
            "usuario": usuario,
            "senha": senha
        })

        if response.status_code == 200:
            dados = response.json()  # { "id": x, "nome": "nome", "tipo": "aluno/professor" }
            resultado_login.configure(text="✅ Login feito com sucesso!", text_color="green")
            app.destroy()
            tela_inicial(dados)
        else:
            resultado_login.configure(text="❌ Usuário ou senha incorretos!", text_color="red")

    except requests.exceptions.ConnectionError:
        resultado_login.configure(text="⚠️ Erro de conexão com o servidor!", text_color="orange")

def mostrar_senhas():
    if campo_senha.cget("show") == "*":
        campo_senha.configure(show="")
    else:
        campo_senha.configure(show="*")

# ===================== TELA PRINCIPAL =====================
def tela_inicial(usuario):
    janela = ctk.CTk()
    janela.title("Painel - Universidade Colinas Brancas")
    janela.geometry("900x650")
    janela.resizable(False, False)


# ===================== CORES =====================
    cor_fundo = "#0066FF"       # Vermelho da borda externa
    cor_barra_topo = "#0066FF"  # Azul da barra superior
    cor_menu = "#0066FF"        # Azul lateral
    cor_conteudo = "#FFFFFF"    # Fundo branco
    cor_card = "#DDDDDD"        # Cinza claro
    cor_indicador = "#00BFA6"   # Verde/azul dos quadrados indicadores

# ===================== FRAME PRINCIPAL =====================

    janela.configure(fg_color=cor_fundo)

# ===================== BARRA SUPERIOR =====================
    barra_topo = ctk.CTkFrame(janela, fg_color=cor_barra_topo, height=40)
    barra_topo.pack(fill="x", side="top")

    titulo = ctk.CTkLabel(
        barra_topo,
        text="Universidade Colinas Brancas",
        font=("Arial", 13, "bold"),
        text_color="white"
)
    titulo.pack(side="left", padx=20)

    frame_usuario = ctk.CTkFrame(barra_topo, fg_color="transparent")
    frame_usuario.pack(side="right", padx=20)

# Quadrado vermelho
    quadrado_professor = ctk.CTkFrame(frame_usuario, width=12, height=12, fg_color="#FF0000", corner_radius=0)
    quadrado_professor.pack(side="right", padx=10)

# Label do professor
    usuario_label = ctk.CTkLabel(
        frame_usuario,
        text="prof",
        font=("Arial", 13, "bold"),
        text_color="white"
    )
    usuario_label.pack(side="left")


# ===================== AREA DE CONTEUDO =====================

    conteudo = ctk.CTkFrame(janela, fg_color=cor_conteudo)
    conteudo.pack(side="right", fill="both", expand=True, padx=10, pady=10)

    cards = [
        {"width": 550, "height": 120}, # Card grande topo
        {"width": 200, "height": 120}, # Pequeno à esquerda
        {"width": 300, "height": 120}, # Médio à direita
        {"width": 550, "height": 220}, # Grande embaixo
    ]

    for i, c in enumerate(cards):
        frame = ctk.CTkFrame(conteudo, fg_color=cor_card, width=c["width"], height=c["height"], corner_radius=6)
        frame.pack(pady=10)
        frame.pack_propagate(False)
        ctk.CTkLabel(frame, text=f"📘 Card {i+1}", text_color="#333333", font=("Arial", 18)).pack(pady=5)


##================================    TURMAS  =======================================================================

    def abrir_turmas():
        nova = ctk.CTkToplevel(janela)
        nova.title("Turmas")
        nova.geometry("900x650")
        nova.resizable(False, False)
        nova.configure(fg_color=cor_conteudo)


        # ===================== BARRA SUPERIOR OBRIGATORIA EM TODAS ABAS =====================
        barra_topo = ctk.CTkFrame(nova, fg_color=cor_barra_topo, height=50, corner_radius=0)
        barra_topo.pack(fill="x", side="top")
        barra_topo.pack_propagate(False)
        
        titulo = ctk.CTkLabel(
        barra_topo,
        text="Universidade Colinas Brancas",
        font=("Arial", 13, "bold"),
        text_color="white"
)
        titulo.pack(side="left", padx=20)

        frame_usuario = ctk.CTkFrame(barra_topo, fg_color="transparent")
        frame_usuario.pack(side="right", padx=20)

# Quadrado vermelho
        quadrado_professor = ctk.CTkFrame(frame_usuario, width=12, height=12, fg_color="#FF0000", corner_radius=0)
        quadrado_professor.pack(side="right", padx=10)

# Label do professor
        usuario_label = ctk.CTkLabel(
            frame_usuario,
            text="prof",
            font=("Arial", 13, "bold"),
            text_color="white"
    )
        usuario_label.pack(side="left")
        

        conteudo_turma = ctk.CTkFrame(nova, fg_color=cor_conteudo)
        conteudo_turma.pack(fill="both", expand=True)
        
        ## DIVIDIR OS ALUNOS POR SALA 4O POR SALA 3 TURMAS  
        
        def mostrar_turma(nome_turma):
            for widget in conteudo_turma.winfo_children():
                widget.destroy()

            ctk.CTkLabel(
                conteudo_turma,
                text=f"TURMA {nome_turma}",
                font=("Arial", 22, "bold"),
                text_color="black"
            ).pack(pady=20)


            tabela_frame = ctk.CTkFrame(conteudo_turma, fg_color="transparent")
            tabela_frame.pack(fill="both", expand=True, padx=20, pady=(0,20))   



            colunas = ["Aluno", "NP1", "NP2", "NPIM", "Nota Final", "Faltas"]

            for j, col in enumerate(colunas):
                ctk.CTkLabel(
                    tabela_frame,
                    text=col,
                    font=("Arial", 16, "bold"),
                    text_color="black"
                ).grid(row=0, column=j, padx=10, pady=8, sticky="nsew")
            
            for j in range(len(colunas)):
                tabela_frame.grid_columnconfigure(j, weight=1, uniform="col")


            # ======= Lista de alunos/onde a imprementacao do banco de dados vai ficar  =======
            alunos = [
                ("Alistar Santos", 7, 7, 7, 0, 2),
                ("Thresh Pereira", 10, 9, 9, 0, 0),
                ("Shen Lima", 8, 9, 8, 0, 1),
                ("Annie Alves", 6, 7, 8, 0, 3),
            ]

           
            for i, aluno in enumerate(alunos,start=1):
                nome, np1, np2, npim, _, faltas = aluno
                nota_final = (np1 + np2 + npim) / 3
                dados = [nome, np1, np2, npim, round(nota_final, 1), faltas]

                
                for j, valor in enumerate(dados):
                    lbl = ctk.CTkLabel(tabela_frame, text=str(valor), font=("Arial", 12))
                    lbl.grid(row=i, column=j, padx=6, pady=6, sticky="nsew")

            botao_voltar = ctk.CTkButton(conteudo_turma, text="Voltar para minhas turmas", command=mostrar_lista_turmas)
            botao_voltar.pack(pady=12)

      

    
        def mostrar_lista_turmas():
            for widget in conteudo_turma.winfo_children():
               widget.destroy()


            ctk.CTkLabel(conteudo_turma, text="Minhas Turmas",font=("Arial", 22, "bold"), text_color="black").pack(pady=20)


            for i in range(1, 5):
                card = ctk.CTkFrame(conteudo_turma, fg_color=cor_menu, corner_radius=10)
                card.pack(pady=10, padx=30, fill="x")

                linha = ctk.CTkFrame(card, fg_color="transparent")
                linha.pack(pady=20, padx=20, fill="x")

                circulo = ctk.CTkFrame(linha, width=80, height=80, fg_color="#FF0000", corner_radius=40)
                circulo.pack(side="left", padx=10)

                ctk.CTkLabel(linha, text=f"ADS {i}", text_color="black", font=("Arial", 24, "bold")).pack(side="left", padx=40)

                card.bind("<Button-1>", lambda e, turma=f"ADS {i}": mostrar_turma(turma))
                linha.bind("<Button-1>", lambda e, turma=f"ADS {i}": mostrar_turma(turma))
                card.bind("<Button-1>", lambda e, turma=f"ADS {i}": mostrar_turma(turma))

        mostrar_lista_turmas()

                         ### PARTE DE TURMA NOTA FALTAS E TALS FINALIZADO 

##================================    ABRIR SERVICOS  =======================================================================

    def abrir_servicos():
        nova = ctk.CTkToplevel(janela)
        nova.geometry("900x650")
        nova.resizable(False, False)
        nova.configure(fg_color=cor_conteudo)
        
                # ===================== BARRA SUPERIOR OBRIGATORIA EM TODAS ABAS =====================
        barra_topo = ctk.CTkFrame(nova, fg_color=cor_barra_topo, height=50, corner_radius=0)
        barra_topo.pack(fill="x", side="top")
        barra_topo.pack_propagate(False)
        
        titulo = ctk.CTkLabel(
        barra_topo,
        text="Universidade Colinas Brancas",
        font=("Arial", 13, "bold"),
        text_color="white"
)
        titulo.pack(side="left", padx=20)

        frame_usuario = ctk.CTkFrame(barra_topo, fg_color="transparent")
        frame_usuario.pack(side="right", padx=20)
        
        usuario_label = ctk.CTkLabel(
            frame_usuario,
            text="prof",
            font=("Arial", 13, "bold"),
            text_color="white"
            )
        usuario_label.pack(side="left")
        quadrado_professor = ctk.CTkFrame(frame_usuario, width=12, height=12, fg_color="#FF0000", corner_radius=0)
        quadrado_professor.pack(side="right", padx=10)
        
    

        ctk.CTkLabel(nova, text="serviços", font=("Arial", 25), text_color="black").pack(anchor="nw", padx=10, pady=10)

        ctk.CTkFrame(
        nova,
        height=2,             
        fg_color="#000000"    
        ).pack(fill="x", padx=0, pady=(0, 10))


        def agendamento_laboratorio():
            new = ctk.CTkToplevel(janela)
            new.title("agendamento laboratorio")
            new.geometry("900x650")
            new.resizable(False, False)
            new.configure(fg_color=cor_conteudo)

                 # ===================== BARRA SUPERIOR OBRIGATORIA EM TODAS ABAS =====================
            barra_topo = ctk.CTkFrame(new, fg_color=cor_barra_topo, height=50, corner_radius=0)
            barra_topo.pack(fill="x", side="top")
            barra_topo.pack_propagate(False)
            
            titulo = ctk.CTkLabel(
            barra_topo,
            text="Universidade Colinas Brancas",
            font=("Arial", 13, "bold"),
            text_color="white"
    )
            titulo.pack(side="left", padx=20)

            frame_usuario = ctk.CTkFrame(barra_topo, fg_color="transparent")
            frame_usuario.pack(side="right", padx=20)
            
            usuario_label = ctk.CTkLabel(
            frame_usuario,
            text="prof",
            font=("Arial", 13, "bold"),
            text_color="white"
            )
            usuario_label.pack(side="left")
            quadrado_professor = ctk.CTkFrame(frame_usuario, width=12, height=12, fg_color="#FF0000", corner_radius=0)
            quadrado_professor.pack(side="right", padx=10)


            ctk.CTkLabel(new, text="Agendamentos dependências", font=("Arial", 25), text_color="black").pack(anchor="nw", padx=10, pady=10)
            ctk.CTkFrame(
            new,
            height=2,             
            fg_color="#000000"    
            ).pack(fill="x", padx=0, pady=(0, 10))

            barra_botoes = ctk.CTkFrame(new, fg_color="transparent")
            barra_botoes.pack(fill="x", padx=20, pady=10)


            def pedir_sala():
                new2 = ctk.CTkToplevel(janela)
                new2.title("pedir livro")
                new2.geometry("900x650")
                new2.resizable(False, False)
                new2.configure(fg_color=cor_conteudo)

            def desmarcar_sala():
                new2 = ctk.CTkToplevel(janela)
                new2.title("pedir livro")
                new2.geometry("900x650")
                new2.resizable(False, False)
                new2.configure(fg_color=cor_conteudo)

            botoes = {
                "pedir sala": pedir_sala,
                "desmarcar sala": desmarcar_sala,
        }



            for i, (nome, func) in enumerate(botoes.items()):
                botao = ctk.CTkButton(
                barra_botoes,
                text=nome,        
                corner_radius=5,
                height=35,
                width=100,         
                font=("Arial", 13, "bold"),
                fg_color=cor_menu,   
                hover_color=cor_menu,  
                text_color="white",
                command=func   
        )
                botao.grid(row=0, column=i, padx=10, pady=5, sticky="nsew")

            for i in range(len(botoes)):
                barra_botoes.grid_columnconfigure(i, weight=1)




        def solicitacao_secretaria():
            new = ctk.CTkToplevel(janela)
            new.title("solicitacao secretaria")
            new.geometry("900x650")
            new.resizable(False, False)
            new.configure(fg_color=cor_conteudo)

            

                    # ===================== BARRA SUPERIOR OBRIGATORIA EM TODAS ABAS =====================
            barra_topo = ctk.CTkFrame(new, fg_color=cor_barra_topo, height=50, corner_radius=0)
            barra_topo.pack(fill="x", side="top")
            barra_topo.pack_propagate(False)
            
            titulo = ctk.CTkLabel(
            barra_topo,
            text="Universidade Colinas Brancas",
            font=("Arial", 13, "bold"),
            text_color="white"
    )
            titulo.pack(side="left", padx=20)

            frame_usuario = ctk.CTkFrame(barra_topo, fg_color="transparent")
            frame_usuario.pack(side="right", padx=20)
            
            usuario_label = ctk.CTkLabel(
            frame_usuario,
            text="prof",
            font=("Arial", 13, "bold"),
            text_color="white"
            )
            usuario_label.pack(side="left")
            quadrado_professor = ctk.CTkFrame(frame_usuario, width=12, height=12, fg_color="#FF0000", corner_radius=0)
            quadrado_professor.pack(side="right", padx=10)


            ctk.CTkLabel(new, text="Solicitações a secretaria", font=("Arial", 25), text_color="black").pack(anchor="nw", padx=10, pady=10)
            ctk.CTkFrame(
            new,
            height=2,             
            fg_color="#000000"    
            ).pack(fill="x", padx=0, pady=(0, 10))

            


            # ===================== FORMULÁRIO =====================
            formulario_frame = ctk.CTkFrame(new, fg_color="transparent")
            formulario_frame.pack(fill="both", expand=True, padx=20, pady=10)

            # Nova Solicitação
            ctk.CTkLabel(formulario_frame, text="Nova Solicitação:", font=("Arial", 14, "bold")).pack(anchor="w", pady=(10,5))
            entrada_solicitacao = ctk.CTkEntry(formulario_frame, placeholder_text="Digite o título da solicitação...")
            entrada_solicitacao.pack(fill="x", pady=(0,10))

            # Descrição
            ctk.CTkLabel(formulario_frame, text="Descrição:", font=("Arial", 14, "bold")).pack(anchor="w", pady=(10,5))
            entrada_descricao = ctk.CTkTextbox(formulario_frame, height=100)
            entrada_descricao.pack(fill="x", pady=(0,10))

            # Anexar Arquivo
            ctk.CTkLabel(formulario_frame, text="Anexar Arquivo:", font=("Arial", 14, "bold")).pack(anchor="w", pady=(10,5))
            def anexar_arquivo():
                from tkinter import filedialog
                arquivo = filedialog.askopenfilename(title="Selecione um arquivo")
                if arquivo:
                    lbl_arquivo.configure(text=arquivo.split("/")[-1])  # mostra só o nome do arquivo
            
            btn_arquivo = ctk.CTkButton(formulario_frame, text="Selecionar Arquivo", command=anexar_arquivo)
            btn_arquivo.pack(anchor="w")
            lbl_arquivo = ctk.CTkLabel(formulario_frame, text="Nenhum arquivo selecionado", font=("Arial", 12), text_color="gray")
            lbl_arquivo.pack(anchor="w", pady=(5,10))
            
            def enviar_solicitacao():
                titulo = entrada_solicitacao.get()
                descricao = entrada_descricao.get("1.0", "end").strip()
                arquivo = arquivo_selecionado if arquivo_selecionado else "Nenhum arquivo"
                print("Título:", titulo)
                print("Descrição:", descricao)
                print("Arquivo:", arquivo)
                ctk.CTkMessageBox.show_info("Enviado!", "Solicitação enviada com sucesso!")

            btn_enviar = ctk.CTkButton(formulario_frame, text="Enviar", command=enviar_solicitacao)
            btn_enviar.pack(pady=20)





        barra_botoes = ctk.CTkFrame(nova, fg_color="transparent")
        barra_botoes.pack(fill="x", padx=20, pady=10)

        botoes = {
            "agendamento laboratorio": agendamento_laboratorio,
            "solicitacao a secretaria": solicitacao_secretaria,
        }



        for i, (nome, func) in enumerate(botoes.items()):
            botao = ctk.CTkButton(
            barra_botoes,
            text=nome,         # pega a chave do dicionário (string)
            corner_radius=5,
            height=35,
            width=100,         
            font=("Arial", 13, "bold"),
            fg_color=cor_menu,   
            hover_color=cor_menu,  
            text_color="white",
            command=func   
        )


            
            botao.grid(row=0, column=i, padx=10, pady=5, sticky="nsew")

            for i in range(len(botoes)):
                barra_botoes.grid_columnconfigure(i, weight=1)




        ctk.CTkLabel(nova, text="Aqui ficam os Serviços", font=("Arial", 20), text_color="black").pack(pady=40)

 
##================================    BIBLIOTECA   =======================================================================

    def abrir_biblioteca():
        nova = ctk.CTkToplevel(janela)
        nova.title("Biblioteca Online")
        nova.geometry("900x650")
        nova.resizable(False, False)
        nova.configure(fg_color=cor_conteudo)

        # ===================== BARRA SUPERIOR OBRIGATORIA EM TODAS ABAS =====================
        barra_topo = ctk.CTkFrame(nova, fg_color=cor_barra_topo, height=50, corner_radius=0)
        barra_topo.pack(fill="x", side="top")
        barra_topo.pack_propagate(False)
        
        titulo = ctk.CTkLabel(
        barra_topo,
        text="Universidade Colinas Brancas",
        font=("Arial", 13, "bold"),
        text_color="white"
)
        titulo.pack(side="left", padx=20)

        frame_usuario = ctk.CTkFrame(barra_topo, fg_color="transparent")
        frame_usuario.pack(side="right", padx=20)


        quadrado_professor = ctk.CTkFrame(frame_usuario, width=12, height=12, fg_color="#FF0000", corner_radius=0)
        quadrado_professor.pack(side="right", padx=10)


        usuario_label = ctk.CTkLabel(
            frame_usuario,
            text="prof",
            font=("Arial", 13, "bold"),
            text_color="white"
    )
        usuario_label.pack(side="left")


        ctk.CTkLabel(nova, text="Biblioteca Online", font=("Arial", 20), text_color="black").pack(pady=40)

        barra_botoes = ctk.CTkFrame(nova, fg_color="transparent")
        barra_botoes.pack(fill="x", padx=20, pady=10)

        def pedir_livro():
                new = ctk.CTkToplevel(janela)
                new.title("pedir livro")
                new.geometry("900x650")
                new.resizable(False, False)
                new.configure(fg_color=cor_conteudo)

        def devolver_livro():
                new = ctk.CTkToplevel(janela)
                new.title("pedir livro")
                new.geometry("900x650")
                new.resizable(False, False)
                new.configure(fg_color=cor_conteudo)

        botoes = {
                "pedir livro": pedir_livro,
                "devolver livro": devolver_livro,
        }



        for i, (nome, func) in enumerate(botoes.items()):
            botao = ctk.CTkButton(
            barra_botoes,
            text=nome,      
            corner_radius=5,
            height=35,
            width=100,         
            font=("Arial", 13, "bold"),
            fg_color=cor_menu,   
            hover_color=cor_menu,  
            text_color="white",
            command=func   
        )


            
            botao.grid(row=0, column=i, padx=10, pady=5, sticky="nsew")

        for i in range(len(botoes)):
            barra_botoes.grid_columnconfigure(i, weight=1)




##================================    FALA PROF   =======================================================================

    def abrir_falaprof():
        nova = ctk.CTkToplevel(janela)
        nova.title("FalaProf")
        nova.geometry("900x650")
        nova.resizable(False, False)
        nova.configure(fg_color=cor_conteudo)

        # ===================== BARRA SUPERIOR OBRIGATORIA EM TODAS ABAS =====================
        barra_topo = ctk.CTkFrame(nova, fg_color=cor_barra_topo, height=50, corner_radius=0)
        barra_topo.pack(fill="x", side="top")
        barra_topo.pack_propagate(False)
        
        titulo = ctk.CTkLabel(
        barra_topo,
        text="Universidade Colinas Brancas",
        font=("Arial", 13, "bold"),
        text_color="white"
)
        titulo.pack(side="left", padx=20)

        frame_usuario = ctk.CTkFrame(barra_topo, fg_color="transparent")
        frame_usuario.pack(side="right", padx=20)

        quadrado_professor = ctk.CTkFrame(frame_usuario, width=12, height=12, fg_color="#FF0000", corner_radius=0)
        quadrado_professor.pack(side="right", padx=10)

        usuario_label = ctk.CTkLabel(
            frame_usuario,
            text="prof",
            font=("Arial", 13, "bold"),
            text_color="white"
    )
        usuario_label.pack(side="left")

        ctk.CTkLabel(nova, text="FalaProf", font=("Arial", 20), text_color="black").pack(anchor="nw", padx=10, pady=10)

        ctk.CTkFrame(
        nova,
        height=2,             
        fg_color="#000000"    
        ).pack(fill="x", padx=0, pady=(0, 10))

        def chat_alunos():
            new = ctk.CTkToplevel(janela)
            new.title("Chat alunos")
            new.geometry("300x500")
            new.resizable(False, False)
            new.configure(fg_color=cor_conteudo)

            barra_topo = ctk.CTkFrame(new, fg_color=cor_barra_topo, height=30, corner_radius=0)
            barra_topo.pack(fill="x", side="top")
            barra_topo.pack_propagate(False)
            
            frame_usuario = ctk.CTkFrame(barra_topo, fg_color="transparent")
            frame_usuario.pack(side="left", padx=20)

            bolinha_nome = ctk.CTkFrame(frame_usuario, width=12, height=12, fg_color="#FF0000", corner_radius=8)
            bolinha_nome.pack(side="left", padx=(0,5),pady=5)

            

            titulo = ctk.CTkLabel(
                frame_usuario,
                text="aluno #### ",
                font=("Arial", 13, "bold"),
                text_color="white"
    )
            titulo.pack(side="left")

            mensagens_frame = ctk.CTkScrollableFrame(new)
            mensagens_frame.pack(fill="both", expand=True, padx=10, pady=(5,0))

    
            entrada_frame = ctk.CTkFrame(new, fg_color="transparent")
            entrada_frame.pack(fill="x", side="bottom", padx=10, pady=10)

            entrada_msg = ctk.CTkEntry(entrada_frame, placeholder_text="Digite sua mensagem...")
            entrada_msg.pack(side="left", fill="x", expand=True, padx=(0,5))
            
            def enviar_mensagem():
                msg = entrada_msg.get()
                if msg.strip() != "":
                    
                    ctk.CTkLabel(mensagens_frame, text=msg, anchor="w", font=("Arial", 12), text_color="black").pack(fill="x", pady=2)
                    entrada_msg.delete(0, "end")
                    

            botao_enviar = ctk.CTkButton(entrada_frame, text="Enviar", command=enviar_mensagem, width=70)
            botao_enviar.pack(side="right")
            



        def chat_turma():
            new = ctk.CTkToplevel(janela)
            new.title("Chat turmas")
            new.geometry("300x500")
            new.resizable(False, False)
            new.configure(fg_color=cor_conteudo)

            barra_topo = ctk.CTkFrame(new, fg_color=cor_barra_topo, height=30, corner_radius=0)
            barra_topo.pack(fill="x", side="top")
            barra_topo.pack_propagate(False)
            
            frame_usuario = ctk.CTkFrame(barra_topo, fg_color="transparent")
            frame_usuario.pack(side="left", padx=20)

            bolinha_nome = ctk.CTkFrame(frame_usuario, width=12, height=12, fg_color="#FF0000", corner_radius=8)
            bolinha_nome.pack(side="left", padx=(0,5),pady=5)

            

            titulo = ctk.CTkLabel(
                frame_usuario,
                text="turma: #### ",
                font=("Arial", 13, "bold"),
                text_color="white"
    )
            titulo.pack(side="left")

            mensagens_frame = ctk.CTkScrollableFrame(new)
            mensagens_frame.pack(fill="both", expand=True, padx=10, pady=(5,0))

    
            entrada_frame = ctk.CTkFrame(new, fg_color="transparent")
            entrada_frame.pack(fill="x", side="bottom", padx=10, pady=10)

            entrada_msg = ctk.CTkEntry(entrada_frame, placeholder_text="Digite sua mensagem...")
            entrada_msg.pack(side="left", fill="x", expand=True, padx=(0,5))
            
            def enviar_mensagem():
                msg = entrada_msg.get()
                if msg.strip() != "":
                    
                    ctk.CTkLabel(mensagens_frame, text=msg, anchor="w", font=("Arial", 12), text_color="black").pack(fill="x", pady=2)
                    entrada_msg.delete(0, "end")
                    

            botao_enviar = ctk.CTkButton(entrada_frame, text="Enviar", command=enviar_mensagem, width=70)
            botao_enviar.pack(side="right")



        def chat_nao_lidos():
            new = ctk.CTkToplevel(janela)
            new.title("Não lidos")
            new.geometry("300x500")
            new.resizable(False, False)
            new.configure(fg_color=cor_conteudo)

            barra_topo = ctk.CTkFrame(new, fg_color=cor_barra_topo, height=30, corner_radius=0)
            barra_topo.pack(fill="x", side="top")
            barra_topo.pack_propagate(False)
            
            frame_usuario = ctk.CTkFrame(barra_topo, fg_color="transparent")
            frame_usuario.pack(side="left", padx=20)

            bolinha_nome = ctk.CTkFrame(frame_usuario, width=12, height=12, fg_color="#FF0000", corner_radius=8)
            bolinha_nome.pack(side="left", padx=(0,5),pady=5)

            

            titulo = ctk.CTkLabel(
                frame_usuario,
                text="mensagens nao lidas",
                font=("Arial", 13, "bold"),
                text_color="white"
    )
            titulo.pack(side="left")
            
            mensagens_frame = ctk.CTkScrollableFrame(new)
            mensagens_frame.pack(fill="both", expand=True, padx=10, pady=(5,0))

    
            entrada_frame = ctk.CTkFrame(new, fg_color="transparent")
            entrada_frame.pack(fill="x", side="bottom", padx=10, pady=10)

            entrada_msg = ctk.CTkEntry(entrada_frame, placeholder_text="Digite sua mensagem...")
            entrada_msg.pack(side="left", fill="x", expand=True, padx=(0,5))
            
            def enviar_mensagem():
                msg = entrada_msg.get()
                if msg.strip() != "":
                    
                    ctk.CTkLabel(mensagens_frame, text=msg, anchor="w", font=("Arial", 12), text_color="black").pack(fill="x", pady=2)
                    entrada_msg.delete(0, "end")
                    

            botao_enviar = ctk.CTkButton(entrada_frame, text="Enviar", command=enviar_mensagem, width=70)
            botao_enviar.pack(side="right")


        def chat_pesquisa():
            new = ctk.CTkToplevel(janela)
            new.title("Pesquisa")
            new.geometry("300x500")
            new.resizable(False, False)
            new.configure(fg_color=cor_conteudo)

            barra_topo = ctk.CTkFrame(new, fg_color=cor_barra_topo, height=30, corner_radius=0)
            barra_topo.pack(fill="x", side="top")
            barra_topo.pack_propagate(False)
            
            frame_usuario = ctk.CTkFrame(barra_topo, fg_color="transparent")
            frame_usuario.pack(side="left", padx=20)

            bolinha_nome = ctk.CTkFrame(frame_usuario, width=12, height=12, fg_color="#FF0000", corner_radius=8)
            bolinha_nome.pack(side="left", padx=(0,5),pady=5)

            

            titulo = ctk.CTkLabel(
                frame_usuario,
                text="Pesquisa",
                font=("Arial", 13, "bold"),
                text_color="white"
    )
            titulo.pack(side="left")

            mensagens_frame = ctk.CTkScrollableFrame(new)
            mensagens_frame.pack(fill="both", expand=True, padx=10, pady=(5,0))

    
            entrada_frame = ctk.CTkFrame(new, fg_color="transparent")
            entrada_frame.pack(fill="x", side="bottom", padx=10, pady=10)

            entrada_msg = ctk.CTkEntry(entrada_frame, placeholder_text="Digite sua mensagem...")
            entrada_msg.pack(side="left", fill="x", expand=True, padx=(0,5))
            
            def enviar_mensagem():
                msg = entrada_msg.get()
                if msg.strip() != "":
                    
                    ctk.CTkLabel(mensagens_frame, text=msg, anchor="w", font=("Arial", 12), text_color="black").pack(fill="x", pady=2)
                    entrada_msg.delete(0, "end")
                    

            botao_enviar = ctk.CTkButton(entrada_frame, text="Enviar", command=enviar_mensagem, width=70)
            botao_enviar.pack(side="right")


        barra_botoes = ctk.CTkFrame(nova, fg_color="transparent")
        barra_botoes.pack(fill="x", padx=20, pady=10)

        botoes = {
            "alunos": chat_alunos,
            "turmas": chat_turma,
            "Não lidos": chat_nao_lidos,
            "pesquisa": chat_pesquisa,
    }



        for i, (nome, func) in enumerate(botoes.items()):
            botao = ctk.CTkButton(
            barra_botoes,
            text=nome,         # pega a chave do dicionário (string)
            corner_radius=5,
            height=35,
            width=100,         
            font=("Arial", 13, "bold"),
            fg_color=cor_menu,   
            hover_color=cor_menu,  
            text_color="white",
            command=func   
    )


        
            botao.grid(row=0, column=i, padx=10, pady=5, sticky="nsew")

        for i in range(len(botoes)):
            barra_botoes.grid_columnconfigure(i, weight=1)




##================================    MEUS DADOS  =======================================================================

    def abrir_dados():
        nova = ctk.CTkToplevel(janela)
        nova.title("Meus Dados")
        nova.geometry("900x650")
        nova.resizable(False, False)
        nova.configure(fg_color=cor_conteudo)

        # ===================== BARRA SUPERIOR OBRIGATORIA EM TODAS ABAS =====================
        barra_topo = ctk.CTkFrame(nova, fg_color=cor_barra_topo, height=50, corner_radius=0)
        barra_topo.pack(fill="x", side="top")
        barra_topo.pack_propagate(False)
        
        titulo = ctk.CTkLabel(
        barra_topo,
        text="Universidade Colinas Brancas",
        font=("Arial", 13, "bold"),
        text_color="white"
)
        titulo.pack(side="left", padx=20)

        frame_usuario = ctk.CTkFrame(barra_topo, fg_color="transparent")
        frame_usuario.pack(side="right", padx=20)

        quadrado_professor = ctk.CTkFrame(frame_usuario, width=12, height=12, fg_color="#FF0000", corner_radius=0)
        quadrado_professor.pack(side="right", padx=10)

        usuario_label = ctk.CTkLabel(
            frame_usuario,
            text="prof",
            font=("Arial", 13, "bold"),
            text_color="white"
    )
        usuario_label.pack(side="left")


        ctk.CTkLabel(nova, text="Informações do Usuário", font=("Arial", 20), text_color="black").pack(pady=40)



# ===================== MENU LATERAL =====================
    menu_lateral = ctk.CTkFrame(janela, fg_color=cor_menu, width=160)
    menu_lateral.pack(side="left", fill="y", padx=10, pady=10)


# ===================== LOOP DOS BOTOES =====================


    botoes = {
        "Turmas": abrir_turmas,
        "Serviços": abrir_servicos,
        "Biblioteca - online": abrir_biblioteca,
        "FalaProf": abrir_falaprof,
        "Meus dados": abrir_dados
    }

    for texto, comando in botoes.items():
        botao = ctk.CTkButton(
            menu_lateral,
            text=texto,
            fg_color="transparent",
            text_color="white",
            hover_color=cor_indicador,
            anchor="w",
            command=comando
        )
        botao.pack(fill="x", pady=2, padx=10)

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

app.mainloop()
