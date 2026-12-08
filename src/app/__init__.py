"""BiblioTech: fábrica da aplicação (MVC com Flask)."""
import os
import sqlite3

from flask import Flask, jsonify, render_template
from werkzeug.exceptions import HTTPException

from . import database
from .errors import ErroNegocio


def create_app(db_path=None):
    app = Flask(__name__)
    app.config["DB_PATH"] = db_path or os.path.join(
        os.path.dirname(os.path.dirname(__file__)), "biblioteca.db")
    database.init_app(app)

    from .controllers.api import api
    app.register_blueprint(api, url_prefix="/api")

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.errorhandler(ErroNegocio)
    def erro_negocio(erro):
        return jsonify(erro=str(erro)), erro.status

    @app.errorhandler(HTTPException)
    def erro_http(erro):
        return jsonify(erro=erro.description), erro.code

    @app.errorhandler(sqlite3.Error)
    def erro_banco(erro):
        app.logger.exception(erro)
        return jsonify(erro="Falha no banco de dados. Tente novamente."), 500

    return app
