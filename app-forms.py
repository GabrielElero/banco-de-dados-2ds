
import tkinter as tk
from tkinter import messagebox
import sqlite3

# Criar/conectar ao banco de dados
conexao = sqlite3.connect("clientes.db")
cursor = conexao.cursor()

# Criar tabela de clientes
cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL,
    telefone TEXT NOT NULL
)
""")

conexao.commit()


# Função para salvar cliente
def salvar_cliente():
    nome = entrada_nome.get()
    email = entrada_email.get()
    telefone = entrada_telefone.get()

    # Verificar se todos os campos foram preenchidos
    if nome == "" or email == "" or telefone == "":
        messagebox.showwarning(
            "Atenção",
            "Preencha todos os campos antes de salvar!"
        )
        return

    # Inserir dados no banco de dados
    cursor.execute(
        "INSERT INTO clientes (nome, email, telefone) VALUES (?, ?, ?)",
        (nome, email, telefone)
    )

    conexao.commit()

    messagebox.showinfo(
        "Sucesso",
        "Cliente cadastrado com sucesso!"
    )

    limpar_formulario()


# Função para limpar os campos
def limpar_formulario():
    entrada_nome.delete(0, tk.END)
    entrada_email.delete(0, tk.END)
    entrada_telefone.delete(0, tk.END)


# Criar janela principal
janela = tk.Tk()
janela.title("Cadastro de Clientes")
janela.geometry("400x350")
janela.resizable(False, False)
janela.configure(bg="#eeeeee")


# Título
titulo = tk.Label(
    janela,
    text="CADASTRO DE CLIENTES",
    font=("Arial", 18, "bold"),
    bg="#eeeeee",
    fg="#333333"
)
titulo.pack(pady=20)


# Campo Nome
tk.Label(
    janela,
    text="Nome:",
    font=("Arial", 11),
    bg="#eeeeee"
).pack()

entrada_nome = tk.Entry(janela, width=40)
entrada_nome.pack(pady=5)


# Campo E-mail
tk.Label(
    janela,
    text="E-mail:",
    font=("Arial", 11),
    bg="#eeeeee"
).pack()

entrada_email = tk.Entry(janela, width=40)
entrada_email.pack(pady=5)


# Campo Telefone
tk.Label(
    janela,
    text="Telefone:",
    font=("Arial", 11),
    bg="#eeeeee"
).pack()

entrada_telefone = tk.Entry(janela, width=40)
entrada_telefone.pack(pady=5)


# Botão Salvar
botao_salvar = tk.Button(
    janela,
    text="Salvar Cliente",
    command=salvar_cliente,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11, "bold"),
    width=20
)
botao_salvar.pack(pady=10)


# Botão Limpar
botao_limpar = tk.Button(
    janela,
    text="Limpar Formulário",
    command=limpar_formulario,
    bg="#f44336",
    fg="white",
    font=("Arial", 11, "bold"),
    width=20
)
botao_limpar.pack(pady=5)


# Iniciar programa
janela.mainloop()

# Fechar conexão ao encerrar
conexao.close()
