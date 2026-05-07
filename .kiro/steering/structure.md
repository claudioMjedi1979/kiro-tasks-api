---
inclusion: always
---

# Estrutura de Diretórios

```
kiro-tasks-api/
├── .kiro/
│   ├── specs/
│   │   └── tasks-api/
│   │       ├── requirements.md   ← Requisitos funcionais e critérios de aceite
│   │       ├── design.md         ← Arquitetura, modelo de dados e contrato da API
│   │       └── tasks.md          ← Checklist de implementação
│   ├── steering/
│   │   ├── product.md            ← Visão do produto e escopo
│   │   ├── structure.md          ← Este arquivo — estrutura de diretórios
│   │   └── tech.md               ← Stack tecnológica e padrões
│   └── hooks/
│       └── pre-commit.json       ← Hook: roda testes antes de cada commit
├── lambda/
│   └── handler.py                ← Funções Lambda (create, list, delete + router)
├── cdk/
│   ├── app.py                    ← Entry point do CDK
│   ├── tasks_stack.py            ← Definição da infraestrutura (DynamoDB, Lambda, APIGW)
│   └── cdk.json                  ← Configuração do CDK
├── tests/
│   ├── conftest.py               ← Fixtures compartilhadas (pytest)
│   └── test_handler.py           ← Testes unitários com moto
├── requirements.txt              ← Dependências de produção (boto3)
├── requirements-dev.txt          ← Dependências de desenvolvimento
├── .gitignore
└── README.md
```

## Convenções

- Todo código de infraestrutura fica em `cdk/`
- Todo código de negócio fica em `lambda/`
- Testes ficam em `tests/` e usam moto para mock da AWS
- Specs do Kiro ficam em `.kiro/specs/tasks-api/`
- Steering files ficam em `.kiro/steering/` e são sempre incluídos no contexto do agente
