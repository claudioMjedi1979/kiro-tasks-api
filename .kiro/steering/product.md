---
inclusion: always
---

# Visão do Produto — Kiro Tasks API

## Objetivo

Demonstrar o fluxo completo de **spec-driven development** com o Kiro IDE, construindo uma API REST serverless de gerenciamento de tarefas do zero.

## Público-alvo

Desenvolvedores que querem entender como o Kiro transforma uma user story em código pronto para produção, usando AWS Lambda, DynamoDB e CDK.

## User Story Principal

> "As a user, I want to create, list, and delete tasks so that I can manage my to-do list via an API."

## Escopo

- API REST com 3 endpoints: criar, listar e deletar tarefas
- Infraestrutura como código via AWS CDK
- Testes unitários com moto (mock AWS)
- Deploy serverless na AWS (Lambda + API Gateway + DynamoDB)

## Fora do Escopo

- Autenticação/autorização
- Atualização de tarefas (PUT/PATCH)
- Interface gráfica (frontend)
- Múltiplos usuários / multi-tenancy
