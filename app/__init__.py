"""Fábrica da aplicação Flask da Auto Center Dois Irmãos."""
import os

from flask import Flask

from . import database
from .errors import registrar_tratadores_de_erro
from .routes import api, paginas


def create_app(caminho_banco=None):
    app = Flask(__name__, static_folder="static", static_url_path="/static")
    app.config["DATABASE"] = caminho_banco or os.environ.get(
        "DATABASE_PATH", os.path.join(os.getcwd(), "oficina.db")
    )

    database.init_app(app)
    app.register_blueprint(api, url_prefix="/api")
    app.register_blueprint(paginas)
    registrar_tratadores_de_erro(app)
    return app
