"""Camada HTTP: API JSON (/api) e páginas HTML estáticas."""
from flask import Blueprint, current_app, jsonify, request

from . import services
from .errors import ErroDeValidacao

api = Blueprint("api", __name__)
paginas = Blueprint("paginas", __name__)


def _corpo_json():
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        raise ErroDeValidacao("Corpo da requisição deve ser um JSON válido.")
    return dados


# ---------- API: veículos ----------

@api.get("/veiculos")
def listar_veiculos():
    return jsonify(services.listar_veiculos())


@api.post("/veiculos")
def criar_veiculo():
    return jsonify(services.criar_veiculo(_corpo_json())), 201


@api.get("/veiculos/<int:veiculo_id>")
def obter_veiculo(veiculo_id):
    return jsonify(services.obter_veiculo(veiculo_id))


@api.put("/veiculos/<int:veiculo_id>")
def atualizar_veiculo(veiculo_id):
    return jsonify(services.atualizar_veiculo(veiculo_id, _corpo_json()))


@api.delete("/veiculos/<int:veiculo_id>")
def excluir_veiculo(veiculo_id):
    services.excluir_veiculo(veiculo_id)
    return "", 204


# ---------- API: ordens de serviço ----------

@api.get("/veiculos/<int:veiculo_id>/ordens")
def listar_ordens(veiculo_id):
    return jsonify(services.listar_ordens(veiculo_id))


@api.post("/veiculos/<int:veiculo_id>/ordens")
def criar_ordem(veiculo_id):
    return jsonify(services.criar_ordem(veiculo_id, _corpo_json())), 201


@api.put("/ordens/<int:ordem_id>")
def atualizar_ordem(ordem_id):
    return jsonify(services.atualizar_ordem(ordem_id, _corpo_json()))


@api.delete("/ordens/<int:ordem_id>")
def excluir_ordem(ordem_id):
    services.excluir_ordem(ordem_id)
    return "", 204


# ---------- Páginas ----------

@paginas.get("/")
def pagina_inicial():
    return current_app.send_static_file("index.html")
