# 📋 Kiro Tasks API

> Mini projeto demonstrando **spec-driven development** com [Kiro](https://kiro.dev) — a IDE agentica da AWS.

Uma API REST serverless para gerenciamento de tarefas, gerada a partir de uma única user story usando Kiro + AWS CDK + Lambda + DynamoDB.

---

## 🏗️ Arquitetura

```
Cliente HTTP
     │
     ▼
API Gateway (REST)
     │
     ├── POST   /tasks       → Lambda: create_task
     ├── GET    /tasks       → Lambda: list_tasks
     └── DELETE /tasks/{id}  → Lambda: delete_task
                                    │
                                    ▼
                              DynamoDB Table
                              (Tasks - on-demand)
```

---

## 🚀 Pré-requisitos

- Python 3.12+
- Node.js 18+ (para AWS CDK)
- AWS CLI configurado (`aws configure`)
- Conta AWS ativa

```bash
# Instalar dependências
pip install -r requirements.txt
pip install -r requirements-dev.txt
npm install -g aws-cdk
```

---

## ⚙️ Deploy

```bash
# 1. Bootstrap do CDK (só na primeira vez)
cd cdk
npm install
cdk bootstrap

# 2. Deploy da stack
cdk deploy TasksApiStack

# 3. Anote o endpoint exibido no output:
# TasksApiStack.ApiUrl = https://xxxxxxxxxx.execute-api.us-east-1.amazonaws.com/prod
```

---

## 📡 Endpoints

### Criar tarefa
```bash
curl -X POST https://<API_URL>/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Estudar Kiro", "description": "Explorar spec-driven development"}'
```

### Listar tarefas
```bash
curl https://<API_URL>/tasks
```

### Deletar tarefa
```bash
curl -X DELETE https://<API_URL>/tasks/<task-id>
```

---

## 🧪 Testes

```bash
pytest tests/ -v
```

---

## 📁 Estrutura do Projeto

```
kiro-tasks-api/
├── .kiro/
│   ├── specs/
│   │   └── tasks-api/
│   │       ├── requirements.md   ← Requisitos gerados pelo Kiro via user story
│   │       ├── design.md         ← Arquitetura e contrato da API
│   │       └── tasks.md          ← Checklist de implementação
│   ├── steering/
│   │   ├── product.md            ← Visão do produto
│   │   ├── structure.md          ← Estrutura de diretórios
│   │   └── tech.md               ← Stack tecnológica
│   └── hooks/
│       └── pre-commit.json       ← Automação: testes antes do commit
├── lambda/
│   └── handler.py                ← Funções Lambda (CRUD + router)
├── cdk/
│   ├── app.py                    ← Entry point CDK
│   ├── tasks_stack.py            ← Definição da infraestrutura
│   └── requirements.txt          ← Dependências CDK
├── tests/
│   ├── conftest.py               ← Fixtures e configuração pytest
│   └── test_handler.py           ← Testes unitários com moto
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
└── README.md
```

---

## 🤖 Como foi gerado com Kiro

1. **User story** → Kiro gerou `.kiro/specs/tasks-api/` automaticamente
2. **Steering** → Arquivos em `.kiro/steering/` guiam o comportamento do agente
3. **Hooks** → `.kiro/hooks/pre-commit.json` roda testes automaticamente
4. **Agentic Chat** → Kiro implementou o handler e o CDK stack

Veja os arquivos em `.kiro/` para entender o fluxo completo.

---

## 📝 Artigo

Este projeto acompanha o artigo:
**"Kiro: a IDE agentica da AWS que transforma specs em código pronto para produção"**

---

## 🧹 Destruir recursos

```bash
cd cdk && cdk destroy TasksApiStack
```

---

## 📄 Licença

MIT
