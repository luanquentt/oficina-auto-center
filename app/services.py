"""Camada de serviço: orquestra validação, regras de negócio e dados."""
from . import repositories as repo
from .errors import Conflito, NaoEncontrado
from .validators import validar_ordem, validar_veiculo


def _exigir_veiculo(veiculo_id):
    veiculo = repo.buscar_veiculo(veiculo_id)
    if veiculo is None:
        raise NaoEncontrado("Veículo não encontrado.")
    return veiculo


def _exigir_ordem(ordem_id):
    ordem = repo.buscar_ordem(ordem_id)
    if ordem is None:
        raise NaoEncontrado("Ordem de serviço não encontrada.")
    return ordem


def _garantir_placa_livre(placa, ignorar_id=None):
    if repo.placa_em_uso(placa, ignorar_id):
        raise Conflito(
            "Já existe um veículo com esta placa.",
            {"placa": "Já existe um veículo com esta placa."},
        )


# ---------- Veículo ----------

def listar_veiculos():
    return repo.listar_veiculos()


def obter_veiculo(veiculo_id):
    return _exigir_veiculo(veiculo_id)


def criar_veiculo(dados):
    veiculo = validar_veiculo(dados)
    _garantir_placa_livre(veiculo["placa"])
    return repo.buscar_veiculo(repo.inserir_veiculo(veiculo))


def atualizar_veiculo(veiculo_id, dados):
    _exigir_veiculo(veiculo_id)
    veiculo = validar_veiculo(dados)
    _garantir_placa_livre(veiculo["placa"], ignorar_id=veiculo_id)
    repo.atualizar_veiculo(veiculo_id, veiculo)
    return repo.buscar_veiculo(veiculo_id)


def excluir_veiculo(veiculo_id):
    """Exclui o veículo e, em cascata (FK), todo o seu histórico."""
    _exigir_veiculo(veiculo_id)
    repo.excluir_veiculo(veiculo_id)


# ---------- Ordem de serviço ----------

def listar_ordens(veiculo_id):
    _exigir_veiculo(veiculo_id)
    return repo.listar_ordens(veiculo_id)


def criar_ordem(veiculo_id, dados):
    _exigir_veiculo(veiculo_id)
    ordem = validar_ordem(dados)
    return repo.buscar_ordem(repo.inserir_ordem(veiculo_id, ordem))


def atualizar_ordem(ordem_id, dados):
    _exigir_ordem(ordem_id)
    ordem = validar_ordem(dados)
    repo.atualizar_ordem(ordem_id, ordem)
    return repo.buscar_ordem(ordem_id)


def excluir_ordem(ordem_id):
    _exigir_ordem(ordem_id)
    repo.excluir_ordem(ordem_id)
