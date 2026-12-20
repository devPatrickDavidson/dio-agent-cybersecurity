"""
Exemplo intencionalmente vulneravel a SQL Injection (CWE-89)
para testes locais de AppSec com o DIO Agent.
"""
import sqlite3


def inicializar_banco() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT, password TEXT, role TEXT)"
    )
    cursor.execute(
        "INSERT INTO usuarios (username, password, role) VALUES ('admin', 'S3nh4F0rt3!', 'administrador')"
    )
    cursor.execute(
        "INSERT INTO usuarios (username, password, role) VALUES ('aluno', 'dio2026', 'usuario')"
    )
    conn.commit()
    return conn


def autenticar(conn: sqlite3.Connection, username: str, password: str):
    cursor = conn.cursor()
    # FALHA PROPOSITAL: concatenacao direta da entrada do usuario na consulta SQL
    query = f"SELECT id, username, role FROM usuarios WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    return cursor.fetchone()


if __name__ == "__main__":
    conexao = inicializar_banco()
    usuario = input("Usuario: ")
    senha = input("Senha: ")

    resultado = autenticar(conexao, usuario, senha)
    if resultado:
        print(f"[+] Acesso concedido: {resultado[1]} (perfil: {resultado[2]})")
    else:
        print("[-] Credenciais invalidas.")
