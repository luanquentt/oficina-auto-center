# Auto Center Dois Irmãos — Sistema de Ordens de Serviço

Aplicação Web para registrar veículos atendidos e o histórico de ordens de serviço de cada um.
Projeto da disciplina N695 — Desenvolvimento de Plataformas Web (Cenário 2: Oficina mecânica).

## Stack

- **Backend:** Python 3 + Flask (API REST em JSON)
- **Persistência:** SQLite (banco de dados relacional, com chave estrangeira)
- **Interface:** HTML + CSS + JavaScript puro (consome a API via `fetch`)
- **Testes:** pytest

## Como executar

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
flask --app wsgi run
```

Abra http://127.0.0.1:5000. O arquivo `oficina.db` é criado automaticamente na primeira execução
(para mudar o local, defina a variável de ambiente `DATABASE_PATH`).

Testes: `pip install pytest && pytest`

## Estrutura (separação em camadas)

```
app/
  routes.py        # camada HTTP: rotas da API e das páginas
  services.py      # camada de serviço: regras de negócio, orquestra validação e dados
  validators.py    # regras de validação de entrada
  repositories.py  # camada de dados: todo o SQL
  database.py      # conexão e esquema do SQLite
  errors.py        # exceções de domínio -> respostas HTTP
  static/          # telas: index.html, veiculo.html, ordens.html (+ api.js, style.css)
tests/test_api.py  # 36 testes automatizados
wsgi.py            # ponto de entrada
```

## API

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/veiculos` | Lista veículos |
| POST | `/api/veiculos` | Cria veículo |
| GET | `/api/veiculos/<id>` | Detalha veículo |
| PUT | `/api/veiculos/<id>` | Atualiza veículo |
| DELETE | `/api/veiculos/<id>` | Exclui veículo (e seu histórico, em cascata) |
| GET | `/api/veiculos/<id>/ordens` | Lista ordens do veículo |
| POST | `/api/veiculos/<id>/ordens` | Cria ordem de serviço |
| PUT | `/api/ordens/<id>` | Atualiza ordem |
| DELETE | `/api/ordens/<id>` | Exclui ordem |

Erros retornam `{"erro": "mensagem", "campos": {"campo": "mensagem"}}` com status 400 (validação),
404 (não encontrado) ou 409 (placa duplicada).

## Regras de validação

- Campos obrigatórios: placa, marca, modelo e cliente (veículo); descrição, valor e data de abertura (ordem).
- Placa no formato antigo (`ABC-1234`) ou Mercosul (`ABC1D23`); é normalizada para maiúsculas e única.
- Valor do serviço maior que zero.
- Data de conclusão (opcional) não pode ser anterior à data de abertura.
- A validação é feita no servidor (e também por `CHECK` no banco); o navegador só exibe as mensagens.

## Publicação

Qualquer serviço que rode Flask serve. Comando de produção: `gunicorn wsgi:app`.

**Atenção à persistência:** hospedagens gratuitas com disco efêmero (como o plano gratuito do Render)
apagam o arquivo SQLite a cada reinício ou novo deploy. Para o link não ficar vazio na correção,
use uma hospedagem com disco persistente ou cadastre alguns dados de exemplo antes de 27/11 e
confira o link de novo perto da data.
