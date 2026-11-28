"""Regras de validação de entrada do cenário (sem acesso a banco ou HTTP)."""
import math
import re
from datetime import date, datetime

from .errors import ErroDeValidacao

# Aceita o padrão antigo (ABC1234 / ABC-1234) e o Mercosul (ABC1D23).
PADRAO_PLACA = re.compile(r"^[A-Z]{3}[0-9][A-Z0-9][0-9]{2}$")
ANO_MINIMO = 1900


def _texto_obrigatorio(dados, campo, rotulo, erros):
    valor = dados.get(campo)
    texto = valor.strip() if isinstance(valor, str) else ""
    if not texto:
        erros[campo] = f"{rotulo} é obrigatório."
        return None
    return texto


def normalizar_placa(placa):
    return placa.strip().upper().replace("-", "")


def _validar_placa(dados, erros):
    texto = _texto_obrigatorio(dados, "placa", "Placa", erros)
    if texto is None:
        return None
    placa = normalizar_placa(texto)
    if not PADRAO_PLACA.match(placa):
        erros["placa"] = "Placa inválida. Use ABC-1234 ou ABC1D23."
        return None
    return placa


def _validar_ano(dados, erros):
    bruto = dados.get("ano")
    if bruto in (None, ""):
        return None
    try:
        ano = int(bruto)
    except (TypeError, ValueError):
        erros["ano"] = "Ano deve ser um número inteiro."
        return None
    limite = date.today().year + 1
    if not ANO_MINIMO <= ano <= limite:
        erros["ano"] = f"Ano deve estar entre {ANO_MINIMO} e {limite}."
        return None
    return ano


def _interpretar_data(texto):
    """Aceita DD/MM/AAAA (formato da tela) ou AAAA-MM-DD (API); None se inválida."""
    for formato in ("%d/%m/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(texto, formato).date()
        except ValueError:
            continue
    return None


def _validar_data(dados, campo, rotulo, erros, obrigatoria):
    bruto = dados.get(campo)
    if bruto in (None, ""):
        if obrigatoria:
            erros[campo] = f"{rotulo} é obrigatória."
        return None
    data = _interpretar_data(str(bruto).strip())
    if data is None:
        erros[campo] = f"{rotulo} inválida. Use o formato DD/MM/AAAA."
        return None
    return data.isoformat()


def _validar_valor(dados, erros):
    bruto = dados.get("valor")
    if bruto in (None, ""):
        erros["valor"] = "Valor do serviço é obrigatório."
        return None
    try:
        texto = str(bruto).strip().replace(",", ".")
        valor = float(texto)
    except ValueError:
        erros["valor"] = "Valor deve ser um número."
        return None
    if not math.isfinite(valor):
        erros["valor"] = "Valor deve ser um número."
        return None
    if valor <= 0:
        erros["valor"] = "Valor do serviço deve ser maior que zero."
        return None
    return round(valor, 2)


def _lancar_se_houver_erros(erros):
    if erros:
        raise ErroDeValidacao("Dados inválidos.", erros)


def validar_veiculo(dados):
    erros = {}
    veiculo = {
        "placa": _validar_placa(dados, erros),
        "marca": _texto_obrigatorio(dados, "marca", "Marca", erros),
        "modelo": _texto_obrigatorio(dados, "modelo", "Modelo", erros),
        "ano": _validar_ano(dados, erros),
        "cliente": _texto_obrigatorio(dados, "cliente", "Cliente", erros),
    }
    _lancar_se_houver_erros(erros)
    return veiculo


def validar_ordem(dados):
    erros = {}
    abertura = _validar_data(dados, "data_abertura", "Data de abertura", erros, True)
    conclusao = _validar_data(dados, "data_conclusao", "Data de conclusão", erros, False)
    if abertura and conclusao and conclusao < abertura:
        erros["data_conclusao"] = (
            "Data de conclusão não pode ser anterior à data de abertura."
        )
    ordem = {
        "descricao": _texto_obrigatorio(dados, "descricao", "Descrição", erros),
        "valor": _validar_valor(dados, erros),
        "data_abertura": abertura,
        "data_conclusao": conclusao,
    }
    _lancar_se_houver_erros(erros)
    return ordem
