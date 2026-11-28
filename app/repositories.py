"""Acesso a dados (SQL). Não conhece HTTP nem regras de negócio."""
from .database import obter_conexao


def _linha_para_dict(linha):
    return dict(linha) if linha is not None else None


# ---------- Veículo ----------

def listar_veiculos():
    linhas = obter_conexao().execute(
        "SELECT * FROM veiculo ORDER BY placa"
    ).fetchall()
    return [dict(linha) for linha in linhas]


def buscar_veiculo(veiculo_id):
    linha = obter_conexao().execute(
        "SELECT * FROM veiculo WHERE id = ?", (veiculo_id,)
    ).fetchone()
    return _linha_para_dict(linha)


def inserir_veiculo(v):
    conexao = obter_conexao()
    cursor = conexao.execute(
        "INSERT INTO veiculo (placa, marca, modelo, ano, cliente) "
        "VALUES (:placa, :marca, :modelo, :ano, :cliente)",
        v,
    )
    conexao.commit()
    return cursor.lastrowid


def atualizar_veiculo(veiculo_id, v):
    conexao = obter_conexao()
    conexao.execute(
        "UPDATE veiculo SET placa = :placa, marca = :marca, modelo = :modelo, "
        "ano = :ano, cliente = :cliente WHERE id = :id",
        {**v, "id": veiculo_id},
    )
    conexao.commit()


def excluir_veiculo(veiculo_id):
    conexao = obter_conexao()
    conexao.execute("DELETE FROM veiculo WHERE id = ?", (veiculo_id,))
    conexao.commit()


def placa_em_uso(placa, ignorar_id=None):
    linha = obter_conexao().execute(
        "SELECT id FROM veiculo WHERE placa = ? AND id IS NOT ?",
        (placa, ignorar_id),
    ).fetchone()
    return linha is not None


# ---------- Ordem de serviço ----------

def listar_ordens(veiculo_id):
    linhas = obter_conexao().execute(
        "SELECT * FROM ordem_servico WHERE veiculo_id = ? "
        "ORDER BY data_abertura DESC, id DESC",
        (veiculo_id,),
    ).fetchall()
    return [dict(linha) for linha in linhas]


def buscar_ordem(ordem_id):
    linha = obter_conexao().execute(
        "SELECT * FROM ordem_servico WHERE id = ?", (ordem_id,)
    ).fetchone()
    return _linha_para_dict(linha)


def inserir_ordem(veiculo_id, o):
    conexao = obter_conexao()
    cursor = conexao.execute(
        "INSERT INTO ordem_servico "
        "(veiculo_id, descricao, valor, data_abertura, data_conclusao) "
        "VALUES (:veiculo_id, :descricao, :valor, :data_abertura, :data_conclusao)",
        {**o, "veiculo_id": veiculo_id},
    )
    conexao.commit()
    return cursor.lastrowid


def atualizar_ordem(ordem_id, o):
    conexao = obter_conexao()
    conexao.execute(
        "UPDATE ordem_servico SET descricao = :descricao, valor = :valor, "
        "data_abertura = :data_abertura, data_conclusao = :data_conclusao "
        "WHERE id = :id",
        {**o, "id": ordem_id},
    )
    conexao.commit()


def excluir_ordem(ordem_id):
    conexao = obter_conexao()
    conexao.execute("DELETE FROM ordem_servico WHERE id = ?", (ordem_id,))
    conexao.commit()
