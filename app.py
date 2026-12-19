"""Exemplo local de login com consulta parametrizada em SQLite.
Este exercicio usa dados ficticios e nao inicia servidor nem acessa rede.
"""
import sqlite3


def autenticar(usuario: str, senha: str) -> bool:
    conexao = sqlite3.connect(":memory:")
    try:
        conexao.execute(
            "CREATE TABLE usuarios (usuario TEXT, senha TEXT)"
        )
        conexao.execute(
            "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
            ("aluna", "senha-de-exemplo"),
        )

        consulta = (
            "SELECT 1 FROM usuarios "
            "WHERE usuario = ? AND senha = ?"
        )
        return conexao.execute(consulta, (usuario, senha)).fetchone() is not None
    finally:
        conexao.close()


if __name__ == "__main__":
    nome = input("Usuario: ")
    segredo = input("Senha: ")
    if autenticar(nome, segredo):
        print("Login aceito")
    else:
        print("Login recusado")