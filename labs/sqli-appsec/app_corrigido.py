"""
Versao corrigida apos analise AppSec com o DIO Agent:
- Consulta parametrizada (previne SQL Injection / CWE-89)
- Armazenamento de senha com hash PBKDF2-HMAC-SHA256 + salt
- Comparacao em tempo constante (hmac.compare_digest)
"""
import hashlib
import hmac
import os
import sqlite3


def gerar_hash_senha(senha: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    if salt is None:
        salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, 100_000)
    return salt, digest


def inicializar_banco() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            salt BLOB NOT NULL,
            password_hash BLOB NOT NULL,
            role TEXT NOT NULL
        )
        """
    )

    for user, pwd, role in [("admin", "S3nh4F0rt3!", "administrador"), ("aluno", "dio2026", "usuario")]:
        salt, pwd_hash = gerar_hash_senha(pwd)
        cursor.execute(
            "INSERT INTO usuarios (username, salt, password_hash, role) VALUES (?, ?, ?, ?)",
            (user, salt, pwd_hash, role),
        )

    conn.commit()
    return conn


def autenticar(conn: sqlite3.Connection, username: str, password: str):
    cursor = conn.cursor()
    # Consulta parametrizada: entrada tratada estritamente como dado, nunca como comando SQL
    cursor.execute(
        "SELECT id, username, salt, password_hash, role FROM usuarios WHERE username = ?",
        (username,),
    )
    registro = cursor.fetchone()
    if not registro:
        return None

    user_id, nome, salt, hash_salvo, role = registro
    _, hash_informado = gerar_hash_senha(password, salt)

    if hmac.compare_digest(hash_salvo, hash_informado):
        return (user_id, nome, role)
    return None


if __name__ == "__main__":
    conexao = inicializar_banco()
    usuario = input("Usuario: ").strip()
    senha = input("Senha: ")

    resultado = autenticar(conexao, usuario, senha)
    if resultado:
        print(f"[+] Acesso concedido: {resultado[1]} (perfil: {resultado[2]})")
    else:
        print("[-] Credenciais invalidas.")
