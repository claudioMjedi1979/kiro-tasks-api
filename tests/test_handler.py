import json
import os

import boto3
import pytest
from moto import mock_aws

# Configura variáveis de ambiente antes de importar o handler
os.environ["TABLE_NAME"] = "Tasks"
os.environ["AWS_DEFAULT_REGION"] = "us-east-1"
os.environ["AWS_ACCESS_KEY_ID"] = "test"
os.environ["AWS_SECRET_ACCESS_KEY"] = "test"


@pytest.fixture
def aws_credentials():
    """Credenciais mock para o moto."""
    os.environ["AWS_ACCESS_KEY_ID"] = "test"
    os.environ["AWS_SECRET_ACCESS_KEY"] = "test"
    os.environ["AWS_SECURITY_TOKEN"] = "test"
    os.environ["AWS_SESSION_TOKEN"] = "test"


@pytest.fixture
def dynamodb_table(aws_credentials):
    """Cria a tabela DynamoDB mockada para cada teste."""
    with mock_aws():
        client = boto3.resource("dynamodb", region_name="us-east-1")
        table = client.create_table(
            TableName="Tasks",
            KeySchema=[{"AttributeName": "id", "KeyType": "HASH"}],
            AttributeDefinitions=[{"AttributeName": "id", "AttributeType": "S"}],
            BillingMode="PAY_PER_REQUEST",
        )
        table.meta.client.get_waiter("table_exists").wait(TableName="Tasks")
        yield table


def make_event(method: str, resource: str, body: dict = None, path_params: dict = None):
    return {
        "httpMethod": method,
        "resource": resource,
        "body": json.dumps(body) if body else None,
        "pathParameters": path_params or {},
    }


# ── Testes: criar tarefa ──────────────────────────────────────────────────────

def test_create_task_success(dynamodb_table):
    with mock_aws():
        from lambda.handler import lambda_handler

        event = make_event("POST", "/tasks", {"title": "Estudar Kiro", "description": "IDE agentica da AWS"})
        result = lambda_handler(event, {})

        assert result["statusCode"] == 201
        body = json.loads(result["body"])
        assert body["title"] == "Estudar Kiro"
        assert body["status"] == "pending"
        assert "id" in body
        assert "createdAt" in body


def test_create_task_without_title(dynamodb_table):
    with mock_aws():
        from lambda.handler import lambda_handler

        event = make_event("POST", "/tasks", {"description": "Sem título"})
        result = lambda_handler(event, {})

        assert result["statusCode"] == 400
        body = json.loads(result["body"])
        assert "error" in body


def test_create_task_empty_title(dynamodb_table):
    with mock_aws():
        from lambda.handler import lambda_handler

        event = make_event("POST", "/tasks", {"title": "   "})
        result = lambda_handler(event, {})

        assert result["statusCode"] == 400


# ── Testes: listar tarefas ────────────────────────────────────────────────────

def test_list_tasks_empty(dynamodb_table):
    with mock_aws():
        from lambda.handler import lambda_handler

        event = make_event("GET", "/tasks")
        result = lambda_handler(event, {})

        assert result["statusCode"] == 200
        body = json.loads(result["body"])
        assert body["tasks"] == []
        assert body["count"] == 0


def test_list_tasks_with_items(dynamodb_table):
    with mock_aws():
        from lambda.handler import lambda_handler

        # Cria duas tarefas
        lambda_handler(make_event("POST", "/tasks", {"title": "Tarefa 1"}), {})
        lambda_handler(make_event("POST", "/tasks", {"title": "Tarefa 2"}), {})

        result = lambda_handler(make_event("GET", "/tasks"), {})

        assert result["statusCode"] == 200
        body = json.loads(result["body"])
        assert body["count"] == 2
        assert len(body["tasks"]) == 2


# ── Testes: deletar tarefa ────────────────────────────────────────────────────

def test_delete_task_success(dynamodb_table):
    with mock_aws():
        from lambda.handler import lambda_handler

        # Cria tarefa
        create_result = lambda_handler(make_event("POST", "/tasks", {"title": "Para deletar"}), {})
        task_id = json.loads(create_result["body"])["id"]

        # Deleta
        delete_event = make_event("DELETE", "/tasks/{id}", path_params={"id": task_id})
        result = lambda_handler(delete_event, {})

        assert result["statusCode"] == 200

        # Confirma que sumiu da lista
        list_result = lambda_handler(make_event("GET", "/tasks"), {})
        body = json.loads(list_result["body"])
        assert body["count"] == 0


def test_delete_task_not_found(dynamodb_table):
    with mock_aws():
        from lambda.handler import lambda_handler

        event = make_event("DELETE", "/tasks/{id}", path_params={"id": "id-inexistente-123"})
        result = lambda_handler(event, {})

        assert result["statusCode"] == 404
        body = json.loads(result["body"])
        assert "error" in body


# ── Testes: método não suportado ──────────────────────────────────────────────

def test_unsupported_method(dynamodb_table):
    with mock_aws():
        from lambda.handler import lambda_handler

        event = make_event("PUT", "/tasks")
        result = lambda_handler(event, {})

        assert result["statusCode"] == 405
