import json
import os
import uuid
from datetime import datetime, timezone

import boto3

dynamodb = boto3.resource("dynamodb")
TABLE_NAME = os.environ.get("TABLE_NAME", "Tasks")
table = dynamodb.Table(TABLE_NAME)


# ── Helpers ──────────────────────────────────────────────────────────────────

def response(status_code: int, body: dict) -> dict:
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET,POST,DELETE,OPTIONS",
        },
        "body": json.dumps(body, ensure_ascii=False),
    }


def parse_body(event: dict) -> dict:
    raw = event.get("body") or "{}"
    if isinstance(raw, str):
        return json.loads(raw)
    return raw


# ── Handlers ─────────────────────────────────────────────────────────────────

def create_task(event: dict) -> dict:
    body = parse_body(event)
    title = (body.get("title") or "").strip()

    if not title:
        return response(400, {"error": "O campo 'title' é obrigatório."})

    if len(title) > 200:
        return response(400, {"error": "O campo 'title' deve ter no máximo 200 caracteres."})

    description = (body.get("description") or "").strip()
    if len(description) > 1000:
        return response(400, {"error": "O campo 'description' deve ter no máximo 1000 caracteres."})

    task = {
        "id": str(uuid.uuid4()),
        "title": title,
        "description": description,
        "status": "pending",
        "createdAt": datetime.now(timezone.utc).isoformat(),
    }

    table.put_item(Item=task)
    return response(201, task)


def list_tasks(event: dict) -> dict:
    result = table.scan()
    items = result.get("Items", [])

    # Paginar resultados do DynamoDB se necessário
    while "LastEvaluatedKey" in result:
        result = table.scan(ExclusiveStartKey=result["LastEvaluatedKey"])
        items.extend(result.get("Items", []))

    # Ordenar por createdAt decrescente
    items.sort(key=lambda x: x.get("createdAt", ""), reverse=True)
    return response(200, {"tasks": items, "count": len(items)})


def delete_task(event: dict) -> dict:
    task_id = (event.get("pathParameters") or {}).get("id", "").strip()

    if not task_id:
        return response(400, {"error": "ID da tarefa não informado."})

    # Verifica se existe antes de deletar
    result = table.get_item(Key={"id": task_id})
    if "Item" not in result:
        return response(404, {"error": f"Tarefa '{task_id}' não encontrada."})

    table.delete_item(Key={"id": task_id})
    return response(200, {"message": f"Tarefa '{task_id}' removida com sucesso."})


# ── Router ───────────────────────────────────────────────────────────────────

def lambda_handler(event: dict, context) -> dict:
    method = event.get("httpMethod", "")
    resource = event.get("resource", "")

    routes = {
        ("POST",   "/tasks"):      create_task,
        ("GET",    "/tasks"):      list_tasks,
        ("DELETE", "/tasks/{id}"): delete_task,
    }

    handler_fn = routes.get((method, resource))

    if handler_fn:
        return handler_fn(event)

    return response(405, {"error": f"Método '{method}' não suportado para '{resource}'."})
