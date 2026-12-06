# API de Chamados de Suporte

## Curso: Analise e Desenvolvimento de sistemas
## Aluno: Joenio Borges de Araujo
## ADS0021

## API de Chamados de Suporte

## Objetivo do Projeto
Implementar o CRUD completo de chamados em memória com Flask e `uv`, documentar as operações com Flasgger (Swagger 2.0) e registar os testes manuais realizados na Swagger UI.

## Instalação das Dependências
Na raiz do repositório, execute:

```bash
uv sync --locked
```

## Execução da Aplicação
Para iniciar o servidor da API:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Documentação (Swagger)
- **Swagger UI:** `http://localhost:5000/apidocs/`
- **Especificação JSON:** `http://localhost:5000/apispec_1.json`

## Endpoints Disponíveis
- `GET /` — Verifica o funcionamento inicial da API (`200`).
- `POST /chamados` — Cadastra um novo chamado em memória (`201`).
- `GET /chamados` — Lista todos os chamados cadastrados (`200`).
- `GET /chamados/{chamado_id}` — Consulta um chamado específico pelo ID (`200` ou `404`).
- `PUT /chamados/{chamado_id}` — Atualiza os dados do chamado preservando o ID (`200` ou `404`).
- `DELETE /chamados/{chamado_id}` — Remove um chamado sem corpo de resposta (`204` ou `404`).