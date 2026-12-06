# Registro de Testes Manuais — CRUD de Chamados (Swagger UI)

## 1. Listar sem registros
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** Status `200` e array vazio `[]`.
- **Status e resultado observados:** Status `200` e corpo `[]`.
- **Indicação de sucesso ou falha:** Sucesso.

## 2. Cadastrar dois chamados diferentes
- **Operação executada:** `POST /chamados` (duas execuções no Swagger UI)
- **JSON enviado (Chamado 1):**
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
- **JSON enviado (Chamado 2):**
```json
{
  "titulo": "Projetor sem sinal",
  "descricao": "O projetor da sala 2 não exibe imagem pelo cabo HDMI.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```
- **Resultado esperado:** Status `201` em ambos, com IDs distintos e `"status": "aberto"`.
- **Status e resultado observados:** Status `201` em ambas as execuções; primeiro chamado criado com `"id": 1` e `"status": "aberto"`, e segundo chamado criado com `"id": 2` e `"status": "aberto"`.
- **Indicação de sucesso ou falha:** Sucesso.

## 3. Listar os chamados
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** Status `200` com os dois chamados cadastrados.
- **Status e resultado observados:** Status `200` retornando o array com os dois chamados (`id: 1` e `id: 2`).
- **Indicação de sucesso ou falha:** Sucesso.

## 4. Consultar cada chamado pelo ID
- **Operação executada:** `GET /chamados/{chamado_id}` para `id = 1` e `id = 2`
- **Resultado esperado:** Status `200` e dados correspondentes de cada chamado.
- **Status e resultado observados:** Status `200` em ambas as consultas, exibindo os dados correspondentes de cada chamado.
- **Indicação de sucesso ou falha:** Sucesso.

## 5. Atualizar o primeiro chamado
- **Operação executada:** `PUT /chamados/{chamado_id}` para `id = 1`
- **JSON enviado:**
```json
{
  "titulo": "Impressora sem conexão - laboratório atualizado",
  "descricao": "A impressora voltou a aparecer na rede após trocar o cabo.",
  "solicitante": "Ana",
  "status": "em andamento",
  "prioridade": "alta"
}
```
- **Resultado esperado:** Status `200`, mesmo ID e campos atualizados.
- **Status e resultado observados:** Status `200`, mantendo `"id": 1` e retornando os campos atualizados.
- **Indicação de sucesso ou falha:** Sucesso.

## 6. Consultar os dois chamados novamente
- **Operação executada:** `GET /chamados/{chamado_id}` para `id = 1` e `id = 2`
- **Resultado esperado:** Status `200` em ambos; primeiro chamado atualizado e segundo preservado.
- **Status e resultado observados:** Status `200` em ambos; chamado `1` com os novos valores e chamado `2` preservado sem alterações.
- **Indicação de sucesso ou falha:** Sucesso.

## 7. Excluir o primeiro chamado
- **Operação executada:** `DELETE /chamados/{chamado_id}` para `id = 1`
- **Resultado esperado:** Status `204`, sem corpo.
- **Status e resultado observados:** Status `204` sem corpo de resposta.
- **Indicação de sucesso ou falha:** Sucesso.

## 8. Consultar o chamado excluído
- **Operação executada:** `GET /chamados/{chamado_id}` para `id = 1`
- **Resultado esperado:** Status `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** Status `404` com mensagem JSON informando que o chamado não foi encontrado.
- **Indicação de sucesso ou falha:** Sucesso.

## 9. Listar novamente
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** Status `200` contendo apenas o segundo chamado.
- **Status e resultado observados:** Status `200` retornando apenas o chamado de `id = 2`.
- **Indicação de sucesso ou falha:** Sucesso.

## 10. Atualizar e excluir um ID inexistente
- **Operação executada:** `PUT /chamados/9999` e `DELETE /chamados/9999`
- **JSON enviado no PUT:**
```json
{
  "titulo": "Teste inexistente",
  "descricao": "Não deve criar registro novo.",
  "solicitante": "Ana",
  "status": "aberto",
  "prioridade": "baixa"
}
```
- **Resultado esperado:** Status `404` em ambas as operações, sem alterar os registros existentes.
- **Status e resultado observados:** Status `404` em ambas as chamadas, mantendo o chamado de `id = 2` intacto e sem criar novo registro.
- **Indicação de sucesso ou falha:** Sucesso.