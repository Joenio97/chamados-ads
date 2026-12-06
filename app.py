from flask import Flask, request
from flasgger import Swagger

app = Flask(__name__)

swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de chamados",
        "version": "0.1",
        "description": "Projeto da disciplina ADS0021"
    }
})

""" Variaveis para salvar os dados do chamado """
chamados = []
proximo_id = 1

"""
ROTAS da aplicação:
"""


@app.get("/")
def inicio():
    """Rota inicial da aplicação
    Verifica se a API está em funcionamento.
    ---
    responses:
      200:
        description: API em funcionamento
    """
    return {
        "mensagem": "API de chamados em funcionamento"
    }


@app.post("/chamados")
def create_chamado():
    """Cadastrar chamado
    Esta rota cadastra os chamados na API
    ---
    parameters:
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, prioridade]
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado criado
    """
    global chamados
    global proximo_id

    chamado = request.get_json()
    chamado["id"] = proximo_id
    chamado["status"] = "aberto"
    chamados.append(chamado)
    proximo_id += 1

    return chamado, 201


@app.get("/chamados")
def get_chamados():
    """Listar chamados
    Retorna todos os chamados cadastrados em memória.
    ---
    responses:
      200:
        description: Lista de chamados
    """
    global chamados
    return chamados


@app.get("/chamados/<int:chamado_id>")
def get_chamados_by_id(chamado_id):
    """Consultar chamado por ID
    Retorna o chamado que tem id == chamado_id.
    ---
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
    responses:
      200:
        description: Chamado encontrado
      404:
        description: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404


@app.put("/chamados/<int:chamado_id>")
def update_chamados(chamado_id):
    """Atualizar chamado
    Atualiza os campos do chamado preservando o ID.
    ---
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, status, prioridade]
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora não aparece na rede.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em andamento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado
      404:
        description: Chamado não encontrado
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            dados = request.get_json()
            dados["id"] = chamado_id
            chamados[indice] = dados
            return dados, 200

    return {"mensagem": "Chamado não encontrado"}, 404


@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """Excluir chamado
    Remove um chamado pelo ID sem retornar corpo.
    ---
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
    responses:
      204:
        description: Chamado removido com sucesso
      404:
        description: Chamado não encontrado
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            chamados.pop(indice)
            return "", 204

    return {"mensagem": "Chamado não encontrado"}, 404