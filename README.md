# API de Chamados de Suporte

## Curso: Analise e Desenvolvimento de sistemas
## Aluno: Joenio Borges de Araujo

## Objetivo do Projeto
Evoluir a API de chamados de suporte em Python e Flask com gerenciamento de ambiente via `uv`, implementando cadastro, listagem e consulta de chamados por identificador em memória.

## Instalação das Dependências
Na raiz do projeto, execute:

```bash
uv sync --locked
```

## Execução da Aplicação
Para executar a aplicação no GitHub Codespaces:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Endpoints e Exemplo de Cadastro

### Endpoints
- `GET /` — Verifica o funcionamento inicial da API (`200 OK`).
- `POST /chamados` — Cadastra um novo chamado em memória e retorna status `201`.
- `GET /chamados` — Lista todos os chamados cadastrados (`200 OK`).
- `GET /chamados/{id}` — Consulta um chamado pelo identificador inteiro (`200 OK` ou `404 Not Found`).

### Exemplo de cadastro (`POST /chamados`)

```bash
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }'
```

Resposta esperada (`201 Created`):

```json
{
  "descricao": "A impressora do laboratório não aparece na rede.",
  "id": 1,
  "prioridade": "media",
  "solicitante": "Ana",
  "status": "aberto",
  "titulo": "Impressora sem conexão"
}
```