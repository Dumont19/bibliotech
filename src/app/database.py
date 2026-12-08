"""Conexão SQLite por requisição e criação do esquema."""
import os
import sqlite3

from flask import current_app, g


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DB_PATH"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(_erro=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_app(app):
    app.teardown_appcontext(close_db)
    with app.app_context():
        caminho = os.path.join(os.path.dirname(__file__), "schema.sql")
        with open(caminho, encoding="utf-8") as arquivo:
            get_db().executescript(arquivo.read())
