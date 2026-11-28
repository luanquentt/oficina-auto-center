# Esqueleto do PDF de entrega (Modelo de Entrega — N695)

Substitua tudo que está entre [colchetes]. Insira capturas de tela onde indicado.
Os links do GitHub devem apontar para o arquivo (e, de preferência, a linha) no repositório.
Lembrete: PDF único, 8 a 20 páginas, com nome completo e matrícula de TODOS na capa.

## 1. Identificação (capa)
N695 — Desenvolvimento de Plataformas Web · Turma [turma] · Cenário 2: Oficina mecânica
| Nome completo | Matrícula |
|---|---|
| [nome 1] | [matrícula 1] |
| [nome 2] | [matrícula 2] |

## 2. Links de acesso
- Repositório: [https://github.com/USUARIO/REPO]
- Aplicação publicada: [https://...]

## 3. Cenário escolhido e justificativa
Escolhemos o Cenário 2 (Oficina mecânica). [Justifique com suas palavras: por que o problema das
fichas de papel faz sentido, por que o histórico por veículo é um bom exemplo de relação 1:N, etc.]

## 4. Visão geral da solução
Aplicação Web para a Auto Center Dois Irmãos registrar veículos e o histórico de ordens de serviço.
- **Veículo:** placa, marca, modelo, ano, cliente.
- **Ordem de Serviço:** descrição, valor, data de abertura, data de conclusão (opcional).
- **Relação:** um veículo tem várias ordens; cada ordem pertence a um único veículo.

## 5. Ferramentas e stack utilizadas
Python 3 + Flask (API REST), SQLite (banco de dados relacional), HTML/CSS/JavaScript puro,
pytest, GitHub, [serviço de hospedagem]. Persistência: **banco de dados** (SQLite) — o serviço
acessa o banco pela camada `repositories.py`.

## 6. Interface
[Captura: lista de veículos]
[Captura: formulário de cadastro/edição de veículo]
[Captura: histórico de ordens com formulário]
Navegação: lista → Novo/Editar → formulário → volta à lista; lista → Histórico → ordens do veículo.

## 7. Serviço Web
Oito operações (criar, listar, atualizar e excluir para cada entidade) — tabela em README.md.
- Rotas: [link para app/routes.py]
- [Captura: exemplo de requisição e resposta — use o navegador (DevTools > Network) ou curl]

## 8. Persistência dos dados
Os dados ficam em um banco SQLite. O esquema (tabelas, chave estrangeira com `ON DELETE CASCADE`
e restrições `CHECK`) está em [link para app/database.py]; todo o SQL fica em
[link para app/repositories.py].

## 9. Validação de entrada e tratamento de erros
Regras: campos obrigatórios, placa válida, valor > 0, conclusão ≥ abertura (+ placa única).
- Código das regras: [link para app/validators.py]
- Tratamento de erros em JSON: [link para app/errors.py]
- [Captura: erros no formulário de veículo]
- [Captura: erros no formulário de ordem de serviço]
- Testes automatizados: [link para tests/test_api.py] — 36 testes.

## 10. Técnicas de clean code aplicadas
- **Nomes significativos:** [link para trecho de validators.py] — funções como `validar_ordem` e constantes como `PADRAO_PLACA` dizem o que fazem.
- **Funções curtas com responsabilidade única:** [link para trecho de validators.py] — uma função valida cada campo.
- **Separação em camadas:** [link para services.py / repositories.py / routes.py] — rotas só tratam HTTP, serviço aplica regras, repositório faz SQL.
- **Ausência de código duplicado:** [link para api.js] — `requisitar()` centraliza todas as chamadas; `mostrarErros()` é reaproveitada pelas telas.

## 11. Declaração de uso de IA generativa
[Preencha com honestidade. Exemplo: "Utilizamos o Claude (Anthropic) como apoio para gerar a
estrutura inicial do código e o esqueleto deste documento. A equipe revisou, testou e é capaz de
explicar todo o código entregue."]
(Atenção: não declarar o uso gera penalidade de -2,0 pontos.)

## 12. Considerações finais e aprendizados da equipe
[Escreva com suas palavras: o que aprenderam (API REST, validação no servidor, SQLite, separação
em camadas) e as dificuldades enfrentadas (publicação, persistência, datas, etc.).]

## 13. Referências
Documentação do Flask (https://flask.palletsprojects.com), documentação do SQLite
(https://www.sqlite.org/docs.html), [outras fontes].
