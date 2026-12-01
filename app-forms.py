
import tkinter as tk
from tkinter import messagebox
import sqlite3

# Conectar ao banco de dados
conexao = sqlite3.connect("clientes.db")
cursor = conexao.cursor()

# Criar tabela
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

    if nome == "" or email == "" or telefone == "":
        messagebox.showwarning(
            "Atenção",
            "Preencha todos os campos!"
        )
        return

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


# Função para limpar formulário
def limpar_formulario():
    entrada_nome.delete(0, tk.END)
    entrada_email.delete(0, tk.END)
    entrada_telefone.delete(0, tk.END)


# Função para visualizar clientes
def visualizar_clientes():
    janela_clientes = tk.Toplevel(janela)
    janela_clientes.title("Clientes Cadastrados")
    janela_clientes.geometry("550x400")
    janela_clientes.configure(bg="#eeeeee")

    tk.Label(
        janela_clientes,
        text="LISTA DE CLIENTES",
        font=("Arial", 16, "bold"),
        bg="#eeeeee"
    ).pack(pady=15)

    # Buscar clientes no banco de dados
    cursor.execute("SELECT * FROM clientes")
    clientes = cursor.fetchall()

    if len(clientes) == 0:
        tk.Label(
            janela_clientes,
            text="Nenhum cliente cadastrado.",
            font=("Arial", 12),
            bg="#eeeeee"
        ).pack(pady=20)
    else:
        # Criar área de exibição
        quadro = tk.Frame(janela_clientes)
        quadro.pack(padx=10, pady=10, fill="both", expand=True)

        lista = tk.Listbox(
            quadro,
            font=("Arial", 10),
            width=75,
            height=15
        )
        lista.pack(side="left", fill="both", expand=True)

        # Barra de rolagem
        rolagem = tk.Scrollbar(quadro)
        rolagem.pack(side="right", fill="y")

        lista.config(yscrollcommand=rolagem.set)
        rolagem.config(command=lista.yview)

        # Exibir os dados
        for cliente in clientes:
            texto = (
                f"ID: {cliente[0]} | "
                f"Nome: {cliente[1]} | "
                f"E-mail: {cliente[2]} | "
                f"Telefone: {cliente[3]}"
            )
            lista.insert(tk.END, texto)


# Criar janela principal
janela = tk.Tk()
janela.title("Cadastro de Clientes")
janela.geometry("400x420")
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
tk.Button(
    janela,
    text="Salvar Cliente",
    command=salvar_cliente,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11, "bold"),
    width=20
).pack(pady=10)


# Botão Limpar
tk.Button(
    janela,
    text="Limpar Formulário",
    command=limpar_formulario,
    bg="#f44336",
    fg="white",
    font=("Arial", 11, "bold"),
    width=20
).pack(pady=5)


# Botão Visualizar Clientes
tk.Button(
    janela,
    text="Visualizar Clientes",
    command=visualizar_clientes,
    bg="#2196F3",
    fg="white",
    font=("Arial", 11, "bold"),
    width=20
).pack(pady=10)


# Iniciar programa
janela.mainloop()

# Fechar conexão
conexao.close()
