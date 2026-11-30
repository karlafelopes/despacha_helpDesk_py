from tkinter import *
from tkinter.ttk import Style
import ctypes
import os

"""Funções de estilo, cores e fontes definidas para utilizar no tk_main"""

######## CORES ######
cor_fundo = "#F8F9FE" #off white azulado
cor_frames = "#E8EBFA" #azul clarinho

cor_texto = "#141A3C" #azul escuro
cor_azul = "#4353FF" #azul
cor_white = "#E8EBFA" #off white
cor_amarelo = "#F5C518" #amarelo
cor_verde = "#4FD1C5" #verde
cor_azulM_txt = "#333ca1" #azul médio

"""cor_prioBaixa = "#EE9b00" #amarelo
cor_prioMedia = "#1A7431" #verde
cor_prioAlta = "#E63946" #vermelho"""

############ FONTES #########
######## CARREGAR FONTE
def carregar_fontes():
    pasta_projeto = os.path.dirname(os.path.abspath(__file__))
    fontes = ["Nunito-Regular.ttf", "Nunito-Bold.ttf", "Nunito-SemiBold.ttf"]
    for nome_ficheiro in fontes:
        caminho_fonte = os.path.join(pasta_projeto, nome_ficheiro)
        if os.path.exists(caminho_fonte):
            ctypes.windll.gdi32.AddFontResourceExW(caminho_fonte, 0x10, 0)
carregar_fontes()

######## FONTEs
fonteH1 = ("Nunito", 24, "bold")
fonteH2 = ("Nunito SemiBold", 11)
fonteH3 = ("Nunito", 10)
font_titulo = ("Nunito", 30, "bold")
font_subtitulo = ("Nunito SemiBold", 12)


############ FUNÇOES
def est_combox_scroll():
    estilo = Style()
    estilo.theme_use("clam")
    estilo.configure("TScrollbar", background=cor_fundo, troughcolor=cor_frames, bordercolor=cor_frames,
                          arrowcolor=cor_azul, relief="flat")
    estilo.map("TScrollbar", background=[("active", cor_fundo), ("pressed", cor_amarelo)],
                    arrowcolor=[("active", cor_azul)])

    estilo.configure("TCombobox", fieldbackground=cor_fundo, background=cor_fundo, foreground=cor_texto,
                          bordercolor=cor_fundo, lightcolor=cor_fundo, darkcolor=cor_fundo,
                          arrowcolor=cor_azul, font=fonteH3, selectbackground=cor_fundo, selectforeground=cor_texto)

    estilo.map("TCombobox", fieldbackground=[("readonly", cor_fundo)], background=[("readonly", cor_fundo), ("active", cor_amarelo)],
                    foreground=[("readonly", cor_texto)], selectbackground=[("readonly", cor_fundo)],
                    selectforeground=[("readonly", cor_texto)], arrowcolor=[("readonly", cor_azul)])

def botao_principal(frame, nome_botao, comando=None):
    botao = Button(frame, text=nome_botao, font=fonteH2, width=15, bg=cor_azul, fg=cor_white, bd=0, relief="flat",
                       activebackground=cor_amarelo, activeforeground=cor_white, command=comando,)

    botao.bind("<Enter>", lambda e: botao.config(bg=cor_amarelo))
    botao.bind("<Leave>", lambda e: botao.config(bg=cor_azul))

    return botao


def botao_secundario(frame, nome_botao, comando=None):
    botao = Button(frame, text=nome_botao, font=fonteH2, width=15, bg=cor_verde, fg=cor_azulM_txt, bd=0, relief="flat",
                   activebackground=cor_amarelo, activeforeground=cor_white, command=comando, )

    botao.bind("<Enter>", lambda e: botao.config(bg=cor_amarelo, fg=cor_white))
    botao.bind("<Leave>", lambda e: botao.config(bg=cor_verde, fg=cor_azulM_txt))

    return botao

def estilo_label(frame, texto, largura:int):
    est_label = Label(frame, text=texto, font=fonteH2, bg=cor_azul, fg=cor_white, width=largura, pady=3)
    return est_label

def estilo_entry(frame, largura: int, **kwargs):
    est_entry = Entry(frame, width=largura, font=fonteH3, fg=cor_texto, **kwargs)
    return est_entry

def item_menu(frame, texto, comando):
    item = Label(frame, text=texto, font=fonteH2, bg=cor_fundo, fg=cor_texto, cursor="hand2", padx=12, pady=4)

    item.bind("<Enter>", lambda e: item.config(bg=cor_azul, fg=cor_white))
    item.bind("<Leave>", lambda e: item.config(bg= cor_fundo,fg=cor_texto))

    item.bind("<Button-1>", lambda e: comando())
    return item

