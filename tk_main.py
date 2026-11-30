from posicao import centrar
import tkinter
from tkinter import *
from tkinter import scrolledtext
from tkinter.messagebox import *
from tkinter.ttk import Treeview, Style, Combobox, Scrollbar
import bcrypt
import ligacao_sqlserver as liga
from estilo import *
from PIL import Image as PILImage, ImageTk, ImageOps

###### GLOBAIS
user_logado = ""
jan_login = None
enome = None
epass = None
janTree = None
tree = None
combox_filtro_prio = None

######################
# FUNÇOES
###################

def login(event=None):
    global user_logado
    con = liga.ligacao()
    if not con:
        showerror("Erro", "Não foi possível ligar com o servidor!")
        return

    cursor = con.cursor()
    cursor.execute("use login;")
    nome = enome.get()
    senha = epass.get()

    sql = f"""
                 select * 
                 from utilizador
                 where nome = ?;
               """
    cursor.execute(sql, (nome,))
    resposta = cursor.fetchone()
    con.close()

    if resposta and resposta[1] == nome:
        nome = resposta[1]
        senhaBD = resposta[2]

        if bcrypt.checkpw(senha.encode(),senhaBD.strip().encode()):
            user_logado = nome.title()
            showinfo("Sucesso", "Login realizado com sucesso!")
            jan_login.destroy()
            abrir_tree()

        else:
            showerror("Credenciais","Password inválida")
    else:
        showwarning("Sem utilizador",
                    "Não existem utilizadores registados com essas credenciais")

def abrir_login():
    global jan_login,enome, epass
    #####################################
    # JANELA DE LOGIN:
    #####################################

    jan_login = Toplevel(janHom)
    jan_login.grab_set()
    jan_login.title("Login")
    jan_login.iconbitmap("icon.ico")
    jan_login.geometry(centrar(jan_login, 1000, 600))
    jan_login.minsize(1000, 600)
    jan_login.configure(bg=cor_fundo)
    jan_login.protocol("WM_DELETE_WINDOW", jan_login.destroy)

    f_logo = Frame(jan_login, bg=cor_fundo)
    f_logo.pack()
    f_logo.configure(bg=cor_fundo, padx=10, pady=20)
    frame = Frame(jan_login)
    frame.configure(bg=cor_frames, padx=30, pady=40, highlightbackground=cor_azul, highlightcolor=cor_azul,
                    highlightthickness=2, )
    frame.pack(expand=True)

    ####logo
    larg_logo = 80
    alt_logo = 80
    img_logo_orig = PILImage.open("logo.png")
    img_logo_red = ImageOps.contain(img_logo_orig, (larg_logo, alt_logo), method=PILImage.Resampling.LANCZOS)
    img_logo = ImageTk.PhotoImage(img_logo_red)

    lbl_logo = Label(f_logo, image=img_logo, bg=cor_fundo, bd=0)
    lbl_logo.image = img_logo
    lbl_logo.grid(row=0, column=0, padx=10)

    lbl_titulo = Label(f_logo, text="Login", font=fonteH1, bg=cor_fundo, fg=cor_azulM_txt)
    lbl_titulo.grid(row=0, column=1, padx=10)


    #### FRAME
    lnome = estilo_label(frame, "Utilizador", 15)
    enome = estilo_entry(frame, 26)
    lpass = estilo_label(frame, "Password", 15)
    epass = estilo_entry(frame, 26, show="*")

    #### GRID
    lnome.grid(row=1, column=0, padx=(20, 0), pady=10, sticky="nsew")
    enome.grid(row=1, column=1, padx=20, pady=10, stick="ew")
    lpass.grid(row=2, column=0, padx=(20, 0), pady=10, sticky="nsew")
    epass.grid(row=2, column=1, padx=20, pady=10, stick="ew")
    enome.focus()

    btn_login = botao_principal(frame, "Login", login)
    btn_registo = botao_secundario(frame, "Novo Registo", lambda: abrir_registo(origem_login=True))
    btn_login.grid(row=3, column=0, padx=(20, 0), pady=(30, 2), sticky="ew")
    btn_registo.grid(row=3, column=1, padx=20, pady=(30, 2), sticky="ew")
    epass.bind('<Return>', login)

def abrir_registo(origem_login=False):
    jan_princ = jan_login if(origem_login and jan_login and jan_login.winfo_exists()) else janHom
    if origem_login and jan_princ == jan_login:
        jan_login.withdraw()

    #########################
    # JANELA REGISTO DE CONTA
    ########################
    jan_reg = Toplevel(jan_princ)
    jan_reg.grab_set()
    jan_reg.iconbitmap("icon.ico")
    jan_reg.title("Registo de Utilizador")
    jan_reg.geometry(centrar(jan_reg, 1000, 600))
    jan_reg.minsize(1000, 600)
    jan_reg.configure(bg=cor_fundo)

    def fechar_registo():
        jan_reg.destroy()
        if origem_login and jan_login and jan_login.winfo_exists():
            jan_login.deiconify()
            jan_login.grab_set()

    jan_reg.protocol("WM_DELETE_WINDOW", fechar_registo)

    def gravar(event=None):
        nome = enome_reg.get().strip()
        senha = epass_reg.get()
        conf_senha = econf_pass_reg.get()

        #### verificações:
        if not nome or not senha:
            showwarning("Aviso", "Preencha todos os campos!", parent=jan_reg)
            return
        if any(letra.isupper() for letra in nome):
            showerror("Erro", "O nome de utilizador deve ser escrito apenas em minúsculas!", parent=jan_reg)
            return
        if senha != conf_senha:
            showerror("Erro", "As passwords não coincidem!", parent=jan_reg)
            return

        con = liga.ligacao()
        if not con:
            showerror("Erro", "Não foi possível ligar ao servidor SQL", parent=jan_reg)
            return
        cursor = con.cursor()
        cursor.execute("use login;")
        cursor.execute("select * from utilizador where nome = ?;", (nome,))
        if cursor.fetchone():
            con.close()
            showerror("Erro", "Esse nome de utilizador já existe!", parent=jan_reg)
            return

        senhaencript = bcrypt.hashpw(senha.encode(), bcrypt.gensalt())
        sql = "insert into utilizador(nome,senha) values (?,?);"
        cursor.execute(sql, (nome, senhaencript.decode()))
        con.commit()
        con.close()
        showinfo("Sucesso", "Conta criada com sucesso!", parent=jan_reg)
        fechar_registo()

    ####### FRAMES
    f_logo = Frame(jan_reg, bg=cor_fundo)
    f_logo.pack()
    f_logo.configure(bg=cor_fundo, padx=10, pady=20)
    frame = Frame(jan_reg)
    frame.configure(bg=cor_frames, padx=30, pady=40, highlightbackground=cor_azul, highlightthickness=4,
                    highlightcolor=cor_azul)
    frame.pack(expand=True)
    ####LOGO
    larg_logo = 80
    alt_logo = 80
    img_logo_orig = PILImage.open("logo.png")
    img_logo_red = ImageOps.contain(img_logo_orig, (larg_logo, alt_logo), method=PILImage.Resampling.LANCZOS)
    img_logo = ImageTk.PhotoImage(img_logo_red)

    lbl_logo = Label(f_logo, image=img_logo, bg=cor_fundo, bd=0)
    lbl_logo.image = img_logo
    lbl_logo.grid(row=0, column=0, padx=10)

    lbl_titulo = Label(f_logo, text="Registo de Conta", font=fonteH1, bg=cor_fundo, fg=cor_azulM_txt)
    lbl_titulo.grid(row=0, column=1, padx=10)

    #### FRAME
    lnome_reg = estilo_label(frame, "Utilizador", 20)
    enome_reg = estilo_entry(frame, 26)

    lpass_reg = estilo_label(frame, "Password", 20)
    epass_reg = estilo_entry(frame, 26, show="*")

    lconf_pass_reg = estilo_label(frame, "Confirmar Password", 20)
    econf_pass_reg = estilo_entry(frame, 26, show="*")

    #### GRID
    lnome_reg.grid(row=1, column=0, padx=(20, 0), pady=10, sticky="nsew")
    enome_reg.grid(row=1, column=1, padx=20, pady=10, stick="ew")
    lpass_reg.grid(row=2, column=0, padx=(20, 0), pady=10, sticky="nsew")
    epass_reg.grid(row=2, column=1, padx=20, pady=10, stick="ew")
    lconf_pass_reg.grid(row=3, column=0, padx=(20, 0), pady=10, sticky="nsew")
    econf_pass_reg.grid(row=3, column=1, padx=20, pady=10, stick="ew")
    enome_reg.focus()

    ###### BOTÕES
    btn_salvar = botao_principal(frame, "Salvar", gravar)
    btn_cancelar = botao_secundario(frame, "Cancelar", fechar_registo)
    btn_salvar.grid(row=4, column=0, padx=(20, 0), pady=(30, 2), sticky="ew")
    btn_cancelar.grid(row=4, column=1, padx=20, pady=(30, 2), sticky="ew")
    econf_pass_reg.bind('<Return>', gravar)

    def fechar_registo():
        jan_reg.destroy()
        if origem_login and jan_login and jan_login.winfo_exists():
         jan_login.deiconify()
         jan_login.grab_set()


def carregar_dados(event=None):
    for item in tree.get_children():
        tree.delete(item)
    prioridade_selec = combox_filtro_prio.get()

    con = liga.ligacao()
    if not con:
        showerror("Erro", "Não foi possível ligar com o servidor!")
        return

    cursor = con.cursor()
    cursor.execute("use helpdesk;")
    if prioridade_selec == "Todas":
        cursor.execute("""
                           select id, nome, prioridade, assunto, dataCriacao, status
                           from chamados
                           where eliminado = 0
                           order by id desc;
                           """)
    else:
        cursor.execute("""
                       select id, nome, prioridade, assunto, dataCriacao, status
                       from chamados
                       where eliminado = 0
                       and prioridade = ?
                       order by id desc;
                       """, (prioridade_selec,))

    for linha in cursor.fetchall():
        data = linha[4].strftime("%d/%m/%Y %H:%M")
        tree.insert("", "end", id=linha[0],
                    values=(linha[0], linha[1], linha[2], linha[3], data, linha[5]))
    con.close()


def obter_dados(id_chamado):
    con = liga.ligacao()
    if not con:
        showerror("Erro", "Não foi possível ligar ao servidor!")
        return
    cursor = con.cursor()
    cursor.execute("use helpdesk;")
    cursor.execute("""
                   select id,
                          nome,
                          prioridade,
                          assunto,
                          mensagem,
                          DataCriacao,
                          status,
                          DataConclusao,
                          ResolvidoPor
                   from chamados
                   where id = ?;
                   """, (id_chamado,))
    resultado = cursor.fetchone()
    con.close()
    return resultado


def criar_janTicket(chamado):
    def fechar_ticket():
        janTicket.grab_release()
        janTicket.destroy()
        janTree.focus_force()

    ######################################
    # JANELA DETALHES DO TICKET
    ######################################
    janTicket = Toplevel(janTree)
    janTicket.title(f"Ticket nº {chamado[0]}")
    janTicket.geometry(centrar(janTicket, 800, 600))
    janTicket.minsize(800, 600)
    janTicket.iconbitmap("icon.ico")
    janTicket.configure(bg=cor_fundo)
    janTicket.grab_set()
    janTicket.protocol("WM_DELETE_WINDOW", fechar_ticket)

    f3 = Frame(janTicket)  # DADOS
    f4 = Frame(janTicket)  # BOTOES
    f3.pack(pady=(20, 5), padx=10)
    f4.pack(pady=(5, 20), padx=10)
    f3.configure(bg=cor_frames, padx=15, pady=15, highlightbackground=cor_azul, highlightcolor=cor_azul,
                 highlightthickness=4)
    f4.configure(bg=cor_fundo, padx=15, pady=15)

    ###### F3 - DADOS DO CHAMADO (só leitura)
    janTicket.option_add("*TCombobox*Listbox.selectBackground", cor_azul)
    janTicket.option_add("*TCombobox*Listbox.selectForeground", cor_white)

    lbl_codigo = estilo_label(f3, "Código", 16)
    ent_codigo = estilo_entry(f3, 55)
    ent_codigo.insert(0, chamado[0])
    ent_codigo.config(state="readonly")

    lbl_nome = estilo_label(f3, "Nome", 16)
    ent_nome = estilo_entry(f3, 55)
    ent_nome.insert(0, chamado[1])
    ent_nome.config(state="readonly")

    lbl_prioridade = estilo_label(f3, "Prioridade", 16)
    ent_prioridade = estilo_entry(f3, 55)
    ent_prioridade.insert(0, chamado[2])
    ent_prioridade.config(state="readonly")

    lbl_assunto = estilo_label(f3, "Assunto", 16)
    ent_assunto = estilo_entry(f3, 55)
    ent_assunto.insert(0, chamado[3])
    ent_assunto.config(state="readonly")

    lbl_mensagem = estilo_label(f3, "Mensagem", 16)
    txt_mensagem = scrolledtext.ScrolledText(f3, width=40, height=6, wrap=WORD, font=fonteH3, fg=cor_texto)
    txt_mensagem.insert("1.0", chamado[4])
    txt_mensagem.config(state="disabled")

    lbl_data = estilo_label(f3, "Data do chamado", 16)
    ent_data = estilo_entry(f3, 55)
    ent_data.insert(0, chamado[5].strftime("%d/%m/%Y %H:%M"))
    ent_data.config(state="readonly")

    lbl_status = estilo_label(f3, "Status", 16)
    status = ("Aberto", "Em resolução", "Fechado")
    combox_status = Combobox(f3, values=status, state="readonly", font=fonteH3)
    combox_status.set(chamado[6])

    lbl_dt_conclusao = estilo_label(f3, "Data de conclusão", 16)
    ent_dt_conclusao = estilo_entry(f3, 55)
    if chamado[7]:
        ent_dt_conclusao.insert(0, chamado[7].strftime("%d/%m/%Y %H:%M"))
        ent_dt_conclusao.config(state="readonly")

    lbl_resolvido = estilo_label(f3, "Resolvido por", 16)
    ent_resolvido = estilo_entry(f3, 55)
    if chamado[8]:
        ent_resolvido.insert(0, chamado[8])
    else:
        ent_resolvido.insert(0, user_logado)
    ent_resolvido.config(state="readonly")

    est_combox_scroll()

    ##### GRID #####
    lbl_codigo.grid(row=0, column=0, pady=4, sticky="nsew")
    ent_codigo.grid(row=0, column=1, padx=20, pady=10, stick="ew")

    lbl_nome.grid(row=1, column=0, pady=4, sticky="nsew")
    ent_nome.grid(row=1, column=1, padx=20, pady=10, stick="ew")

    lbl_prioridade.grid(row=2, column=0, pady=4, sticky="nsew")
    ent_prioridade.grid(row=2, column=1, padx=20, pady=10, stick="ew")

    lbl_assunto.grid(row=3, column=0, pady=4, sticky="nsew")
    ent_assunto.grid(row=3, column=1, padx=20, pady=10, stick="ew")

    lbl_mensagem.grid(row=4, column=0, pady=4, sticky="nw")
    txt_mensagem.grid(row=4, column=1, padx=20, pady=10, stick="ew")

    lbl_data.grid(row=5, column=0, pady=4, sticky="nsew")
    ent_data.grid(row=5, column=1, padx=20, pady=10, stick="ew")

    lbl_status.grid(row=6, column=0, pady=4, sticky="nsew")
    combox_status.grid(row=6, column=1, padx=20, pady=10, stick="ew")

    lbl_dt_conclusao.grid(row=7, column=0, pady=4, sticky="nsew")
    ent_dt_conclusao.grid(row=7, column=1, padx=20, pady=10, stick="ew")

    lbl_resolvido.grid(row=8, column=0, pady=4, sticky="nsew")
    ent_resolvido.grid(row=8, column=1, padx=20, pady=10, stick="ew")

    ####### F4 - BOTÕES
    btn_salvar = botao_principal(f4, "Salvar", lambda: salvar_alteracoes(
                            ent_codigo.get(),
                            combox_status.get(),
                            ent_resolvido.get(),
                            janTicket))
    btn_cancelar = botao_secundario(f4, "Cancelar", fechar_ticket)

    btn_salvar.grid(row=0, column=0, padx=20)
    btn_cancelar.grid(row=0, column=1, padx=20)


def abrir_chamado():
    selecionado = tree.selection()
    if not selecionado:
        showwarning("Aviso", "Selecione um chamado!")
        return
    id_chamado = int(selecionado[0])
    chamado = obter_dados(id_chamado)
    if chamado:
        criar_janTicket(chamado)


def salvar_alteracoes(id_chamado, nv_status, resolvido_por, janCham ):
    if not id_chamado:
        showwarning("Aviso", "O ID do chamado é inválido!")
        return

    con = liga.ligacao()
    if not con:
        showerror("Erro", "Não foi possível ligar ao servidor!")
        return
    try:
        cursor = con.cursor()
        cursor.execute("use helpdesk;")

        if nv_status == "Fechado":
            sql = """
                   UPDATE chamados
                    SET status = ?,
                        dataConclusao = GETDATE(),
                        resolvidoPor = ?
                   where id = ?;
                   """
            cursor.execute(sql, (nv_status, resolvido_por, id_chamado))
        else:
            sql = """
                  update chamados
                  SET status        = ?,
                      dataConclusao = NULL,
                      resolvidoPor  = ?
                  where id = ?;
                  """
            cursor.execute(sql, (nv_status, resolvido_por, id_chamado))

        con.commit()
        showinfo("Sucesso", f"Chamado nº {id_chamado} atualizado com sucesso!")
        janCham.destroy()
        carregar_dados()
    except Exception as e:
        showerror("Erro no Banco", f"Falha ao guardar as alterações:\n{e}")
    finally:
        con.close()


def abrir_tree():
    global janTree, tree, combox_filtro_prio
    janHom.withdraw()

    #######################
    ## TREEVIEW
    #######################
    janTree = Toplevel(janHom)
    janTree.title("Despacha - Tickets")
    janTree.iconbitmap("icon.ico")
    janTree.geometry(centrar(janTree, 1000, 700))
    janTree.minsize(1000, 700)
    janTree.configure(bg=cor_frames)
    janTree.protocol("WM_DELETE_WINDOW", janHom.destroy)

    ####### BOTAO SAIR >> janHom
    def voltar_princ():
        janTree.destroy()
        janHom.deiconify()

    ############ FRAMES
    f_titulo = Frame(janTree)  # titulo
    f0 = Frame(janTree)  # acima da tree
    f1 = Frame(janTree)  # tree
    f2 = Frame(janTree)  # botoes
    f_titulo.pack(fill=X)
    f0.pack(fill=X)
    f1.pack(fill=BOTH, expand=True, padx=15, pady=(0, 5))
    f2.pack(pady=(10, 30), padx=10)
    f_titulo.configure(bg=cor_fundo, padx=10, pady=10, highlightbackground=cor_azulM_txt, highlightcolor=cor_azulM_txt,
                       highlightthickness=2)
    f0.configure(bg=cor_frames, padx=15, pady=15)
    f1.configure(bg=cor_frames, padx=15, pady=15, highlightbackground=cor_azul, highlightcolor=cor_azul,
                 highlightthickness=4)
    f2.configure(bg=cor_frames)
    f1.grid_rowconfigure(1, weight=1)
    f1.grid_columnconfigure(0, weight=1)
    f0.grid_columnconfigure(1, weight=1)
    f0_esq = Frame(f0, bg=cor_frames)
    f0_dir = Frame(f0, bg=cor_frames)
    ######LOGO
    larg_logo = 80
    alt_logo = 80
    img_logo_orig = PILImage.open("logo.png")
    img_logo_red = ImageOps.contain(img_logo_orig, (larg_logo, alt_logo), method=PILImage.Resampling.LANCZOS)
    img_logo = ImageTk.PhotoImage(img_logo_red)

    lbl_logo = Label(f_titulo, image=img_logo, bg=cor_fundo, bd=0)
    lbl_logo.image = img_logo
    lbl_logo.grid(row=0, column=0, padx=10)

    lbl_titulo = Label(f_titulo, text="Registar Ticket", font=fonteH1, bg=cor_fundo, fg=cor_azulM_txt)
    lbl_titulo.grid(row=0, column=1, padx=10)
    #####F0 -titulo, prioridade, pesquisar
    titulo = Label(f0, text="Tickets", font=fonteH1, bg=cor_frames, fg=cor_texto)
    lbl_user = Label(f0_esq, text="User:", font=fonteH3, bg=cor_frames, fg=cor_texto)
    ent_user = Entry(f0_esq, font=fonteH3, bg=cor_frames, fg=cor_texto, width=16, relief="flat")

    janTree.option_add("*TCombobox*Listbox.selectBackground", cor_azul)
    janTree.option_add("*TCombobox*Listbox.selectForeground", cor_white)

    lbl_prioridade = Label(f0_dir, text="Prioridade:", font=fonteH3, bg=cor_frames, fg=cor_texto, pady=3)
    prioridade = ("Todas", "Baixa", "Média", "Alta")
    combox_filtro_prio = Combobox(f0_dir, values=prioridade, state="readonly", font=fonteH3, width=16)
    combox_filtro_prio.set("Todas")

    #### GRID
    titulo.grid(row=0, column=0, pady=(0, 10), columnspan=3, sticky="ew")
    f0_esq.grid(row=1, column=0, sticky="w")
    f0_dir.grid(row=1, column=2, sticky="se")

    lbl_user.grid(row=0, column=0, padx=(0, 2), pady=5, sticky="w")
    ent_user.grid(row=0, column=1, padx=2, pady=5, sticky="w")
    ent_user.insert(0, user_logado.title())
    ent_user.config(state="readonly")

    lbl_prioridade.grid(row=1, column=0, padx=(0, 2), pady=5, sticky="e")
    combox_filtro_prio.grid(row=1, column=1, padx=2, pady=5, sticky="e")
    combox_filtro_prio.bind("<<ComboboxSelected>>", carregar_dados)

    #### F1 -tree
    estilo_tree = Style()
    estilo_tree.theme_use("clam")
    estilo_tree.configure("Treeview", background=cor_fundo, foreground=cor_texto, fieldbackground=cor_fundo,
                          rowheight=28, font=fonteH3, borderwidth=0)
    estilo_tree.configure("Treeview.Heading", background=cor_azul, foreground=cor_white,
                          rowheight=28, font=fonteH2, relief="flat")

    estilo_tree.map("Treeview", background=[("selected", cor_verde)], foreground=[("selected", cor_azulM_txt)])
    estilo_tree.map("Treeview.Heading", background=[("active", cor_frames)], foreground=[("active", cor_azul)])
    est_combox_scroll()

    tree = Treeview(f1, columns=("A", "B", "C", "D", "E", "F"), show="headings")
    tree.grid(row=1, column=0, sticky="nsew")

    ###colunas:
    tree.heading("A", text="Código")
    tree.heading("B", text="Nome")
    tree.heading("C", text="Prioridade")
    tree.heading("D", text="Assunto")
    tree.heading("E", text="Data do chamado")  # automática
    tree.heading("F", text="Status")

    tree.column("A", width=100, anchor="center", stretch=True)
    tree.column("B", width=150, anchor="w", stretch=True)
    tree.column("C", width=100, anchor="center", stretch=True)
    tree.column("D", width=170, anchor="center", stretch=True)
    tree.column("E", width=150, anchor="center", stretch=True)
    tree.column("F", width=150, anchor="center", stretch=True)

    scroll = Scrollbar(f1, command=tree.yview)
    scroll.grid(row=1, column=1, sticky="ns")
    tree.configure(yscrollcommand=scroll.set)
    estilo_tree.configure("TScrollbar", background=cor_fundo, troughcolor=cor_frames, bordercolor=cor_frames,
                          arrowcolor=cor_azul, relief="flat")
    estilo_tree.map("TScrollbar", background=[("active", cor_fundo), ("pressed", cor_amarelo)],
                    arrowcolor=[("active", cor_azul)])

    ####### f2 - botões
    btn_abrir = botao_principal(f2, "Abrir Chamado", abrir_chamado)
    btn_sair = botao_secundario(f2, "Sair", voltar_princ)
    btn_abrir.grid(row=0, column=0, padx=20)
    btn_sair.grid(row=0, column=1, padx=20)
    carregar_dados()


def abrir_reg_ticket():
    #############################
    # REGISTAR TICKET
    #############################
    janRegTic = Toplevel(janHom)
    janRegTic.grab_set()
    janRegTic.title("Registo de Ticket")
    janRegTic.geometry(centrar(janRegTic, 800, 600))
    janRegTic.minsize(800, 600)
    janRegTic.iconbitmap("icon.ico")
    janRegTic.configure(bg=cor_fundo)

    def enviar_chamado():
        nome = ent_nome.get().capitalize().strip()
        prioridade = combox_prioridade.get()
        assunto = combox_assunto.get()
        mensagem = txt_mensagem.get("1.0", "end-1c").strip()

        if not (nome and prioridade and assunto and mensagem):
            showwarning("Aviso", "Todos os campos são de preeenchimento obrigatório!")
            return

        con = liga.ligacao()
        if not con:
            showerror("Erro", "Não é possível ligar com servidor SQL")
            return

        cursor = con.cursor()
        cursor.execute("use helpdesk;")
        sql = f"""insert into chamados(nome,prioridade, assunto, mensagem) values (?,?,?,?);"""
        cursor.execute(sql, (nome, prioridade, assunto, mensagem))
        con.commit()
        showinfo("Sucesso", "Dados gravados com sucesso na Base de Dados")
        janRegTic.destroy()

    ####### FRAMES
    f0 = Frame(janRegTic)  # titulo
    f1 = Frame(janRegTic)
    f2 = Frame(janRegTic)
    f0.pack()
    f1.pack()
    f2.pack()
    f0.configure(bg=cor_fundo, padx=10, pady=20)
    f1.configure(bg=cor_frames, padx=10, pady=20, highlightbackground=cor_azul, highlightcolor=cor_azul,
                 highlightthickness=4)
    f2.configure(bg=cor_fundo, padx=10, pady=20)

    ####logo
    larg_logo = 80
    alt_logo = 80
    img_logo_orig = PILImage.open("logo.png")
    img_logo_red = ImageOps.contain(img_logo_orig, (larg_logo, alt_logo), method=PILImage.Resampling.LANCZOS)
    img_logo = ImageTk.PhotoImage(img_logo_red)

    lbl_logo = Label(f0, image=img_logo, bg=cor_fundo, bd=0)
    lbl_logo.image = img_logo
    lbl_logo.grid(row=0, column=0, padx=10)

    lbl_titulo = Label(f0, text="Registar Ticket", font=fonteH1, bg=cor_fundo, fg=cor_azulM_txt)
    lbl_titulo.grid(row=0, column=1, padx=10)

    ################ F1
    lbl_nome = Label(f1, text="Nome", font=fonteH2, bg=cor_azul, fg=cor_white, width=12, pady=3)
    ent_nome = Entry(f1, font=fonteH3, bg=cor_fundo, fg=cor_texto, width=42)

    janRegTic.option_add("*TCombobox*Listbox.selectBackground", cor_azul)
    janRegTic.option_add("*TCombobox*Listbox.selectForeground", cor_white)

    lbl_assunto = estilo_label(f1, "Assunto", 12)
    assunto = ("Acesso a sistemas", "Alteração de Password", "Erros no Microsoft 365", "Impressora",
               "Instabilidade de software", "Problemas com Login", "Problemas com Periféricos",
               "Sem acesso à internet")
    combox_assunto = Combobox(f1, values=assunto, state="readonly", font=fonteH3, width=40)

    lbl_prioridade = estilo_label(f1, "Prioridade", 12)
    prioridade = ("Baixa", "Média", "Alta")
    combox_prioridade = Combobox(f1, values=prioridade, state="readonly", font=fonteH3, width=40)

    lbl_mensagem = estilo_label(f1, "Mensagem", 12)
    txt_mensagem = scrolledtext.ScrolledText(f1, width=40, height=10, wrap=tkinter.WORD, font=fonteH3,
                                             bg=cor_fundo, fg=cor_texto)
    est_combox_scroll()

    #### GRID
    lbl_nome.grid(row=0, column=0, padx=10, pady=10, stick="w")
    ent_nome.grid(row=0, column=1, padx=10, pady=10, stick="w")
    lbl_prioridade.grid(row=1, column=0, padx=10, stick="w")
    combox_prioridade.grid(row=1, column=1, padx=10, pady=10, stick="w")
    lbl_assunto.grid(row=2, column=0, padx=10, stick="w")
    combox_assunto.grid(row=2, column=1, padx=10, pady=10, stick="w")
    lbl_mensagem.grid(row=3, column=0, padx=10, pady=10, stick="nw")
    txt_mensagem.grid(row=3, column=1, padx=10, pady=10, stick="w")

    ###### f2 - BOTÕES
    btn_enviar = botao_principal(f2, "Enviar", enviar_chamado)
    btn_cancelar = botao_secundario(f2, "Cancelar", janRegTic.destroy)
    btn_enviar.grid(row=0, column=0, padx=20, pady=(30, 2))
    btn_cancelar.grid(row=0, column=1, padx=20, pady=(30, 2))

def redimensionar_bkg(event):
    if event.widget != f2:
        return
    largura = event.width
    altura = event.height

    if largura > 1 and altura > 1:
        img_redimensionada = ImageOps.contain(
            img_bkg_orig, (largura, altura),
            method=PILImage.Resampling.LANCZOS
        )
        img_bkg = ImageTk.PhotoImage(img_redimensionada)
        lbl_bkg.configure(image=img_bkg)
        lbl_bkg.image = img_bkg

################################
#JANELA PRINCIPAL - HOME
##################################
janHom = Tk()
janHom.title("Help Desk")
janHom.iconbitmap("icon.ico")
janHom.geometry(centrar(janHom, 800, 600))
janHom.minsize(800, 600)
janHom.configure(bg=cor_frames)

#### FRAMES
f0 = Frame(janHom, bg=cor_fundo, padx=15, pady=15) #titulo
f1 = Frame(janHom, bg=cor_fundo, padx=15, pady=6) #menu
f2 = Frame(janHom) #imagem
f0.pack(fill=X)
linha_top = Frame(janHom, bg=cor_azulM_txt, height=2)
linha_top.pack(fill=X)
f1.pack(fill=X)
linha_bx = Frame(janHom, bg=cor_azulM_txt, height=2)
linha_bx.pack(fill=X)
f2.pack(fill=BOTH, expand=True)

###### F0 - TITULO  E BUBTITULO
larg_logo = 80
alt_logo = 80
img_logo_orig = PILImage.open("logo.png")
img_logo_red = ImageOps.contain(img_logo_orig, (larg_logo, alt_logo), method=PILImage.Resampling.LANCZOS)
img_logo = ImageTk.PhotoImage(img_logo_red)

#### logo
f0.columnconfigure(0, minsize=larg_logo)
f0.columnconfigure(1, weight=1)
f0.columnconfigure(2, minsize=larg_logo)
lbl_logo = Label(f0, image=img_logo, bg=cor_fundo, bd=0)
lbl_logo.image = img_logo
lbl_logo.grid(row=0, column=0, rowspan=2, sticky="w", padx=20)

#### titulo
lbl_titulo = Label(f0, text="Despacha", bg=cor_fundo, fg=cor_azul, font=font_titulo)
lbl_subtitulo = Label(f0, text="Gestão de tickets de suporte simples, rápida e sem complicações.",
                      bg=cor_fundo, fg=cor_azulM_txt, font=font_subtitulo )
lbl_titulo.grid(row=0, column=1, pady=(5, 2))
lbl_subtitulo.grid(row=1, column=1, pady=(0, 5))

####### F1 - MENU
menu_login = item_menu(f1, "Login", abrir_login)
menu_registar = item_menu(f1, "Registar Conta", lambda: abrir_registo(origem_login=False))
menu_ticket = item_menu(f1, "Registar Ticket", abrir_reg_ticket)

menu_login.grid(row=0, column=0, padx=(0, 10))
menu_registar.grid(row=0, column=1, padx=(0, 10))
menu_ticket.grid(row=0, column=2)

#### IMAGEM
img_bkg_orig = PILImage.open("img_bkg.jpg")
lbl_bkg = Label(f2, bd=0, bg=cor_frames)
lbl_bkg.place(x=0, y=0, relwidth=1, relheight=1)

f2.bind("<Configure>", redimensionar_bkg)




janHom.mainloop()