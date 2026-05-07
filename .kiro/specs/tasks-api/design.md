# Design — Tasks API

## Architecture Overview

```
Cliente HTTP
     │
     ▼
API Gateway (REST) — prod stage
     │
     ├── POST   /tasks       ─┐
     ├── GET    /tasks        ├─► Lambda: kiro-tasks-handler
     └── DELETE /tasks/{id}  ─┘         (handler.lambda_handler)
                                               │
                                               ▼
                                       DynamoDB Table: Tasks
                                       (partition key: id — String)
                                       (billing: PAY_PER_REQUEST)
```

---

## Components

### 1. API Gateway (REST)
- Stage: `prod`
- CORS habilitado para todas as origens
- Integração via `LambdaIntegration` (proxy)
- Recursos:
  - `/tasks` → POST, GET
  - `/tasks/{id}` → DELETE

### 2. AWS Lambda
- Runtime: Python 3.12
- Handler: `handler.lambda_handler`
- Timeout: 10 segundos
- Memory: 256 MB
- Variável de ambiente: `TABLE_NAME`
- Permissões IAM mínimas: `PutItem`, `Scan`, `GetItem`, `DeleteItem`

### 3. DynamoDB
- Tabela: `Tasks`
- Partition key: `id` (String — UUID v4)
- Billing: PAY_PER_REQUEST (on-demand)
- RemovalPolicy: DESTROY (alterar para RETAIN em produção)

---

## Data Model

### Task Item (DynamoDB)

| Atributo    | Tipo   | Descrição                              |
|-------------|--------|----------------------------------------|
| `id`        | String | UUID v4 — partition key                |
| `title`     | String | Título da tarefa (máx. 200 chars)      |
| `description` | String | Descrição opcional (máx. 1000 chars) |
| `status`    | String | Estado da tarefa — sempre `"pending"`  |
| `createdAt` | String | ISO 8601 UTC timestamp                 |

---

## API Contract

### POST /tasks

**Request:**
```json
{
  "title": "Estudar Kiro",
  "description": "Explorar spec-driven development"
}
```

**Response 201:**
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Estudar Kiro",
  "description": "Explorar spec-driven development",
  "status": "pending",
  "createdAt": "2025-07-15T10:30:00.000000+00:00"
}
```

**Response 400:**
```json
{ "error": "O campo 'title' é obrigatório." }
```

---

### GET /tasks

**Response 200:**
```json
{
  "tasks": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "title": "Estudar Kiro",
      "description": "Explorar spec-driven development",
      "status": "pending",
      "createdAt": "2025-07-15T10:30:00.000000+00:00"
    }
  ],
  "count": 1
}
```

---

### DELETE /tasks/{id}

**Response 200:**
```json
{ "message": "Tarefa '550e8400-...' removida com sucesso." }
```

**Response 404:**
```json
{ "error": "Tarefa '550e8400-...' não encontrada." }
```

---

## Lambda Router Design

```python
routes = {
    ("POST",   "/tasks"):      create_task,
    ("GET",    "/tasks"):      list_tasks,
    ("DELETE", "/tasks/{id}"): delete_task,
}
```

O roteamento é feito via tupla `(httpMethod, resource)` extraída do evento do API Gateway. Funções de handler são isoladas e recebem o evento completo.

---

## Infrastructure as Code (CDK)

Stack: `TasksApiStack`

```
TasksApiStack
├── TasksTable       (AWS::DynamoDB::Table)
├── TasksHandler     (AWS::Lambda::Function)
├── TasksApi         (AWS::ApiGateway::RestApi)
│   ├── /tasks       POST, GET
│   └── /tasks/{id}  DELETE
├── Output: ApiUrl
└── Output: TableName
```

---

## Correctness Properties (Property-Based Testing)

As seguintes propriedades devem ser verificadas via testes:

| Propriedade | Descrição |
|-------------|-----------|
| **P1 — Idempotência de leitura** | GET /tasks após N creates retorna exatamente N tarefas |
| **P2 — Persistência** | Toda tarefa criada com sucesso (201) aparece no GET subsequente |
| **P3 — Remoção total** | Após deletar todas as tarefas, GET retorna count=0 |
| **P4 — Validação de título** | Qualquer título vazio ou só espaços retorna 400 |
| **P5 — Unicidade de ID** | Dois creates com o mesmo título geram IDs distintos |
| **P6 — Ordenação** | GET retorna tarefas em ordem decrescente de createdAt |
