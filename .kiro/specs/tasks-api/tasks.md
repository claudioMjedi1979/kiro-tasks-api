# Tasks — Tasks API Implementation

## Checklist de Implementação

### 1. Infraestrutura (CDK)

- [x] 1.1 Criar tabela DynamoDB `Tasks` com partition key `id` (String) e billing PAY_PER_REQUEST
- [x] 1.2 Criar função Lambda com runtime Python 3.12, timeout 10s, memory 256MB
- [x] 1.3 Configurar variável de ambiente `TABLE_NAME` na Lambda
- [x] 1.4 Conceder permissões mínimas IAM à Lambda (PutItem, Scan, GetItem, DeleteItem)
- [x] 1.5 Criar REST API no API Gateway com stage `prod` e CORS habilitado
- [x] 1.6 Mapear rotas: POST /tasks, GET /tasks, DELETE /tasks/{id}
- [x] 1.7 Exportar outputs: `ApiUrl` e `TableName`

### 2. Lambda Handler

- [x] 2.1 Implementar helper `response(status_code, body)` com headers CORS
- [x] 2.2 Implementar helper `parse_body(event)` para deserializar JSON do body
- [x] 2.3 Implementar `create_task`: validação de título, geração de UUID, persistência no DynamoDB
- [x] 2.4 Implementar `list_tasks`: scan com paginação, ordenação por `createdAt` decrescente
- [x] 2.5 Implementar `delete_task`: verificação de existência, remoção, resposta 404 se não encontrado
- [x] 2.6 Implementar `lambda_handler` com roteamento por `(httpMethod, resource)`
- [x] 2.7 Retornar 405 para métodos não suportados

### 3. Testes Unitários

- [x] 3.1 Configurar fixtures pytest com moto (mock DynamoDB)
- [x] 3.2 Teste: criar tarefa com sucesso → 201 + campos obrigatórios
- [x] 3.3 Teste: criar tarefa sem título → 400
- [x] 3.4 Teste: criar tarefa com título vazio/espaços → 400
- [x] 3.5 Teste: listar tarefas em tabela vazia → 200 + count=0
- [x] 3.6 Teste: listar tarefas com itens → 200 + count correto
- [x] 3.7 Teste: deletar tarefa existente → 200 + confirmação de remoção
- [x] 3.8 Teste: deletar tarefa inexistente → 404
- [x] 3.9 Teste: método não suportado → 405

### 4. Configuração do Projeto

- [x] 4.1 Criar `requirements.txt` com `boto3`
- [x] 4.2 Criar `requirements-dev.txt` com pytest, moto, flake8, aws-cdk-lib
- [x] 4.3 Criar `cdk/cdk.json` com configurações do CDK
- [ ] 4.4 Criar `.gitignore` com venv, __pycache__, .pytest_cache, cdk.out
- [ ] 4.5 Criar `conftest.py` para resolver import do módulo `lambda`

### 5. Kiro Specs & Steering

- [x] 5.1 Criar `requirements.md` com user story, requisitos funcionais e critérios de aceite
- [x] 5.2 Criar `design.md` com arquitetura, modelo de dados, contrato da API e propriedades de correção
- [x] 5.3 Criar `tasks.md` com checklist de implementação
- [x] 5.4 Criar `steering/product.md` com visão do produto
- [x] 5.5 Criar `steering/structure.md` com estrutura de diretórios
- [x] 5.6 Criar `steering/tech.md` com stack tecnológica
- [ ] 5.7 Criar `hooks/pre-commit.json` com automação de testes
