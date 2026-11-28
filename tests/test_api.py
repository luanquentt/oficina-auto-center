import pytest

from app import create_app


@pytest.fixture
def cliente(tmp_path):
    app = create_app(str(tmp_path / "teste.db"))
    app.config["TESTING"] = True
    return app.test_client()


VEICULO_OK = {
    "placa": "abc-1234",
    "marca": "Fiat",
    "modelo": "Uno",
    "ano": 2015,
    "cliente": "João Silva",
}

ORDEM_OK = {
    "descricao": "Troca de óleo",
    "valor": "150,50",
    "data_abertura": "2026-03-10",
    "data_conclusao": "2026-03-11",
}


def criar_veiculo(cliente, **alteracoes):
    resposta = cliente.post("/api/veiculos", json={**VEICULO_OK, **alteracoes})
    assert resposta.status_code == 201, resposta.get_json()
    return resposta.get_json()


# ---------- Veículo ----------

def test_crud_de_veiculo(cliente):
    criado = criar_veiculo(cliente)
    assert criado["placa"] == "ABC1234"  # normalizada

    assert len(cliente.get("/api/veiculos").get_json()) == 1

    resposta = cliente.put(
        f"/api/veiculos/{criado['id']}", json={**VEICULO_OK, "cliente": "Maria"}
    )
    assert resposta.status_code == 200
    assert resposta.get_json()["cliente"] == "Maria"

    assert cliente.delete(f"/api/veiculos/{criado['id']}").status_code == 204
    assert cliente.get(f"/api/veiculos/{criado['id']}").status_code == 404


@pytest.mark.parametrize("campo", ["placa", "marca", "modelo", "cliente"])
def test_veiculo_campos_obrigatorios(cliente, campo):
    resposta = cliente.post("/api/veiculos", json={**VEICULO_OK, campo: "  "})
    assert resposta.status_code == 400
    assert campo in resposta.get_json()["campos"]


@pytest.mark.parametrize("placa", ["ABC1234", "abc-1234", "ABC1D23", "abc1d23"])
def test_placas_validas(cliente, placa):
    assert cliente.post("/api/veiculos", json={**VEICULO_OK, "placa": placa}).status_code == 201


@pytest.mark.parametrize("placa", ["ABC123", "AB1234", "1234ABC", "ABCD123", "ABC-12345", "###1234"])
def test_placas_invalidas(cliente, placa):
    resposta = cliente.post("/api/veiculos", json={**VEICULO_OK, "placa": placa})
    assert resposta.status_code == 400
    assert "placa" in resposta.get_json()["campos"]


def test_placa_duplicada(cliente):
    criar_veiculo(cliente)
    resposta = cliente.post("/api/veiculos", json={**VEICULO_OK, "placa": "ABC1234"})
    assert resposta.status_code == 409


def test_atualizar_mantendo_a_propria_placa(cliente):
    criado = criar_veiculo(cliente)
    resposta = cliente.put(f"/api/veiculos/{criado['id']}", json=VEICULO_OK)
    assert resposta.status_code == 200


def test_corpo_que_nao_e_json(cliente):
    resposta = cliente.post("/api/veiculos", data="texto", content_type="text/plain")
    assert resposta.status_code == 400


# ---------- Ordem de serviço ----------

def test_crud_de_ordem(cliente):
    veiculo = criar_veiculo(cliente)
    url = f"/api/veiculos/{veiculo['id']}/ordens"

    resposta = cliente.post(url, json=ORDEM_OK)
    assert resposta.status_code == 201
    ordem = resposta.get_json()
    assert ordem["valor"] == 150.5

    assert len(cliente.get(url).get_json()) == 1

    resposta = cliente.put(f"/api/ordens/{ordem['id']}", json={**ORDEM_OK, "descricao": "Alinhamento"})
    assert resposta.status_code == 200
    assert resposta.get_json()["descricao"] == "Alinhamento"

    assert cliente.delete(f"/api/ordens/{ordem['id']}").status_code == 204
    assert cliente.get(url).get_json() == []


@pytest.mark.parametrize("campo", ["descricao", "valor", "data_abertura"])
def test_ordem_campos_obrigatorios(cliente, campo):
    veiculo = criar_veiculo(cliente)
    resposta = cliente.post(
        f"/api/veiculos/{veiculo['id']}/ordens", json={**ORDEM_OK, campo: ""}
    )
    assert resposta.status_code == 400
    assert campo in resposta.get_json()["campos"]


@pytest.mark.parametrize("valor", [0, "0", -10, "-0,01", "abc", "nan", "inf"])
def test_valor_deve_ser_maior_que_zero(cliente, valor):
    veiculo = criar_veiculo(cliente)
    resposta = cliente.post(
        f"/api/veiculos/{veiculo['id']}/ordens", json={**ORDEM_OK, "valor": valor}
    )
    assert resposta.status_code == 400
    assert "valor" in resposta.get_json()["campos"]


def test_conclusao_anterior_a_abertura_e_rejeitada(cliente):
    veiculo = criar_veiculo(cliente)
    resposta = cliente.post(
        f"/api/veiculos/{veiculo['id']}/ordens",
        json={**ORDEM_OK, "data_abertura": "2026-03-10", "data_conclusao": "2026-03-09"},
    )
    assert resposta.status_code == 400
    assert "data_conclusao" in resposta.get_json()["campos"]


def test_conclusao_no_mesmo_dia_e_aceita(cliente):
    veiculo = criar_veiculo(cliente)
    resposta = cliente.post(
        f"/api/veiculos/{veiculo['id']}/ordens",
        json={**ORDEM_OK, "data_abertura": "2026-03-10", "data_conclusao": "2026-03-10"},
    )
    assert resposta.status_code == 201


def test_conclusao_e_opcional(cliente):
    veiculo = criar_veiculo(cliente)
    resposta = cliente.post(
        f"/api/veiculos/{veiculo['id']}/ordens", json={**ORDEM_OK, "data_conclusao": ""}
    )
    assert resposta.status_code == 201
    assert resposta.get_json()["data_conclusao"] is None


def test_data_invalida(cliente):
    veiculo = criar_veiculo(cliente)
    resposta = cliente.post(
        f"/api/veiculos/{veiculo['id']}/ordens", json={**ORDEM_OK, "data_abertura": "31/02/2026"}
    )
    assert resposta.status_code == 400


def test_datas_no_formato_dia_mes_ano(cliente):
    veiculo = criar_veiculo(cliente)
    resposta = cliente.post(
        f"/api/veiculos/{veiculo['id']}/ordens",
        json={**ORDEM_OK, "data_abertura": "10/03/2026", "data_conclusao": "11/03/2026"},
    )
    assert resposta.status_code == 201
    ordem = resposta.get_json()
    assert ordem["data_abertura"] == "2026-03-10"
    assert ordem["data_conclusao"] == "2026-03-11"


def test_conclusao_anterior_valida_tambem_no_formato_br(cliente):
    veiculo = criar_veiculo(cliente)
    resposta = cliente.post(
        f"/api/veiculos/{veiculo['id']}/ordens",
        json={**ORDEM_OK, "data_abertura": "10/03/2026", "data_conclusao": "09/03/2026"},
    )
    assert resposta.status_code == 400
    assert "data_conclusao" in resposta.get_json()["campos"]


def test_ordem_em_veiculo_inexistente(cliente):
    assert cliente.post("/api/veiculos/999/ordens", json=ORDEM_OK).status_code == 404
    assert cliente.get("/api/veiculos/999/ordens").status_code == 404


def test_excluir_veiculo_remove_o_historico(cliente):
    veiculo = criar_veiculo(cliente)
    ordem = cliente.post(f"/api/veiculos/{veiculo['id']}/ordens", json=ORDEM_OK).get_json()
    cliente.delete(f"/api/veiculos/{veiculo['id']}")
    resposta = cliente.put(f"/api/ordens/{ordem['id']}", json=ORDEM_OK)
    assert resposta.status_code == 404


def test_paginas_estaticas_respondem(cliente):
    assert cliente.get("/").status_code == 200
    for pagina in ("veiculo.html", "ordens.html", "api.js", "style.css"):
        assert cliente.get(f"/static/{pagina}").status_code == 200
