"""Versão corrigida do app.py: consulta parametrizada.

Em um sistema real, guarde também a senha como hash (ex.: bcrypt), nunca em texto puro.
"""
import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    conn.execute("INSERT INTO usuarios VALUES ('admin', 'senha-de-teste')")
    return conn


def login(conn, usuario, senha):
    # CORRIGIDO: os valores vão separados do comando SQL (placeholders)
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    return conn.execute(query, (usuario, senha)).fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print("Login OK" if login(conn, usuario, senha) else "Login negado")
