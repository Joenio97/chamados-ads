# API de Chamados de Suporte

## Curso: Analise e Desenvolvimento de Sistemas

## Estudante
Joenio Borges de Araujo — ADS0021

## Objetivo do Projeto
Implementar o CRUD completo de chamados com persistência em banco de dados SQLite utilizando Flask e `uv`, com documentação interativa via Flasgger (Swagger 2.0).

## Requisitos e Instalação das Dependências
- Python 3.12+ e gerenciador de pacotes `uv`.

Na raiz do repositório, instale as dependências com:

```bash
uv sync --locked
```

## Inicialização do Banco de Dados
Para criar o arquivo SQLite em `instance/chamados.sqlite` a partir do `schema.sql` (sem apagar registros caso o banco já exista):

```bash
uv run flask --app app init-db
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
- `GET /` — Verifica o funcionamento da API (`200`).
- `POST /chamados` — Cadastra um novo chamado no SQLite com status inicial `aberto` (`201` ou `400`).
- `GET /chamados` — Lista todos os chamados persistidos no banco (`200`).
- `GET /chamados/{chamado_id}` — Consulta um chamado específico pelo ID (`200` ou `404`).
- `PUT /chamados/{chamado_id}` — Atualiza os campos do chamado preservando o ID (`200`, `400` ou `404`).
- `DELETE /chamados/{chamado_id}` — Remove um chamado do banco sem corpo de resposta (`204` ou `404`).

## Exemplos de JSON

### Cadastro (`POST /chamados`)
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

### Atualização (`PUT /chamados/{chamado_id}`)
```json
{
  "titulo": "Impressora sem conexão - atualizado",
  "descricao": "Cabo de rede substituído e teste realizado.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em andamento"
}
```
