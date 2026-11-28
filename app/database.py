"""Camada de dados: conexão SQLite e criação do esquema."""
import sqlite3

from flask import current_app, g

ESQUEMA = """
CREATE TABLE IF NOT EXISTS veiculo (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    placa   TEXT    NOT NULL UNIQUE,
    marca   TEXT    NOT NULL,
    modelo  TEXT    NOT NULL,
    ano     INTEGER,
    cliente TEXT    NOT NULL
);

CREATE TABLE IF NOT EXISTS ordem_servico (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    veiculo_id     INTEGER NOT NULL
                   REFERENCES veiculo(id) ON DELETE CASCADE,
    descricao      TEXT    NOT NULL,
    valor          REAL    NOT NULL CHECK (valor > 0),
    data_abertura  TEXT    NOT NULL,
    data_conclusao TEXT,
    CHECK (data_conclusao IS NULL OR data_conclusao >= data_abertura)
);

CREATE INDEX IF NOT EXISTS idx_ordem_veiculo ON ordem_servico(veiculo_id);
"""


def obter_conexao():
    if "db" not in g:
        conexao = sqlite3.connect(current_app.config["DATABASE"])
        conexao.row_factory = sqlite3.Row
        conexao.execute("PRAGMA foreign_keys = ON")
        g.db = conexao
    return g.db


def fechar_conexao(_erro=None):
    conexao = g.pop("db", None)
    if conexao is not None:
        conexao.close()


def criar_tabelas(app):
    conexao = sqlite3.connect(app.config["DATABASE"])
    conexao.executescript(ESQUEMA)
    conexao.commit()
    conexao.close()


def init_app(app):
    app.teardown_appcontext(fechar_conexao)
    criar_tabelas(app)
