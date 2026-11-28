"""Exceções de domínio e conversão delas em respostas HTTP."""
from flask import jsonify


class ErroDeDominio(Exception):
    status = 400

    def __init__(self, mensagem, campos=None):
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.campos = campos or {}


class ErroDeValidacao(ErroDeDominio):
    status = 400


class NaoEncontrado(ErroDeDominio):
    status = 404


class Conflito(ErroDeDominio):
    status = 409


def registrar_tratadores_de_erro(app):
    @app.errorhandler(ErroDeDominio)
    def tratar_erro_de_dominio(erro):
        corpo = {"erro": erro.mensagem, "campos": erro.campos}
        return jsonify(corpo), erro.status

    @app.errorhandler(404)
    def tratar_404(_erro):
        return jsonify({"erro": "Recurso não encontrado.", "campos": {}}), 404

    @app.errorhandler(405)
    def tratar_405(_erro):
        return jsonify({"erro": "Método não permitido.", "campos": {}}), 405
