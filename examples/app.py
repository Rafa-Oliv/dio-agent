"""Aplicação de LABORATÓRIO propositalmente vulnerável (SQL Injection).

Use apenas na sua própria máquina, para testar o DIO Agent.
NUNCA publique este código em produção.
"""
import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    conn.execute("INSERT INTO usuarios VALUES ('admin', 'senha-de-teste')")
    return conn


def login(conn, usuario, senha):
    # VULNERÁVEL: o SQL é montado juntando o que a pessoa digitou
    query = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    return conn.execute(query).fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print("Login OK" if login(conn, usuario, senha) else "Login negado")
