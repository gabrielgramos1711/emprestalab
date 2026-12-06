"""Acesso ao banco SQLite (sem bibliotecas extras)."""
import sqlite3

from werkzeug.security import generate_password_hash

SCHEMA = """
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    login TEXT UNIQUE NOT NULL,
    senha_hash TEXT NOT NULL,
    nome TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS equipamentos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo TEXT UNIQUE NOT NULL,
    nome TEXT NOT NULL,
    situacao TEXT NOT NULL DEFAULT 'disponivel'
);
CREATE TABLE IF NOT EXISTS emprestimos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    equipamento_id INTEGER NOT NULL REFERENCES equipamentos(id),
    pessoa TEXT NOT NULL,
    data_saida TEXT NOT NULL,
    prazo TEXT NOT NULL,
    devolvido_em TEXT
);
"""


def conectar(caminho: str) -> sqlite3.Connection:
    conn = sqlite3.connect(caminho)
    conn.row_factory = sqlite3.Row
    return conn


def iniciar_banco(caminho: str) -> None:
    conn = conectar(caminho)
    conn.executescript(SCHEMA)
    existe = conn.execute(
        "SELECT 1 FROM usuarios WHERE login = 'admin'"
    ).fetchone()
    if not existe:
        conn.execute(
            "INSERT INTO usuarios (login, senha_hash, nome) VALUES (?, ?, ?)",
            ("admin", generate_password_hash("Admin@123"), "Administrador"),
        )
    conn.commit()
    conn.close()
