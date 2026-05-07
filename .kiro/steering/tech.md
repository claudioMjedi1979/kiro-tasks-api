---
inclusion: always
---

# Stack Tecnológica

## Linguagem

- **Python 3.12** — runtime da Lambda e scripts CDK

## AWS Services

- **AWS Lambda** — execução serverless do handler
- **Amazon DynamoDB** — persistência de tarefas (on-demand)
- **Amazon API Gateway** (REST) — exposição dos endpoints HTTP

## Infrastructure as Code

- **AWS CDK v2** (Python) — definição e deploy da infraestrutura
- Stack: `TasksApiStack` em `cdk/tasks_stack.py`

## Testes

- **pytest** — framework de testes
- **moto** (`mock_aws`) — mock dos serviços AWS em testes unitários

## Qualidade de Código

- **flake8** — linting Python (PEP 8)

## Padrões

- Respostas HTTP sempre em JSON com headers CORS
- IDs gerados via `uuid.uuid4()`
- Timestamps em ISO 8601 UTC (`datetime.now(timezone.utc).isoformat()`)
- Variáveis de ambiente para configuração (`TABLE_NAME`)
- Permissões IAM mínimas (least privilege)
