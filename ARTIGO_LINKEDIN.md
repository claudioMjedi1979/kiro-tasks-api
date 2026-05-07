# Artigo LinkedIn — Kiro AWS

---

🚀 **Kiro: a IDE agentica da AWS que transforma specs em código pronto para produção**

Você já passou horas tentando transformar um backlog confuso em código funcional? O Kiro chegou para mudar isso.

Em julho de 2025, a AWS lançou o **Kiro** — uma IDE agentica baseada no VS Code que inverte a lógica do desenvolvimento com IA. Enquanto ferramentas como Copilot e Cursor geram código a partir de prompts soltos, o Kiro introduz o **spec-driven development**: a especificação é a fonte da verdade, e o código é um artefato gerado a partir dela.

A demanda foi tão alta que, dias após o lançamento, a AWS precisou criar lista de espera. Em novembro de 2025, entrou em disponibilidade geral.

---

🔑 **O que torna o Kiro diferente?**

**1. Specs estruturadas**
A partir de uma simples user story, o Kiro gera automaticamente três arquivos:
- `requirements.md` — requisitos em formato EARS
- `design.md` — arquitetura, modelo de dados e endpoints
- `tasks.md` — checklist de implementação

**2. Agent Hooks**
Automações acionadas por eventos do ciclo de desenvolvimento. Quer rodar testes toda vez que salvar um `.py`? É uma linha no `hooks.yaml`.

**3. Steering files**
Arquivos markdown que guiam o comportamento do agente com o contexto do seu projeto — stack, padrões de código, estrutura de diretórios.

**4. Contexto persistente**
Diferente de outros copilotos, o Kiro mantém contexto entre sessões e entende múltiplos repositórios como uma tarefa unificada.

---

💡 **Na prática: construindo uma API serverless do zero**

Para demonstrar o poder do Kiro, criei um mini projeto open source: uma API REST de tarefas com **AWS Lambda + DynamoDB + API Gateway**, construída via spec-driven development com **AWS CDK**.

A user story foi essa:

> "As a user, I want to create, list, and delete tasks so that I can manage my to-do list via an API."

A partir disso, o Kiro gerou os specs, eu refinei o steering com a stack escolhida (Python 3.12 + CDK), e em poucos minutos tinha:

✅ Handler Lambda com roteamento, validação e tratamento de erros
✅ CDK stack com DynamoDB, Lambda e API Gateway
✅ Testes unitários com moto (mock AWS)
✅ Hooks configurados para rodar testes automaticamente
✅ Documentação gerada junto com o código

O que normalmente levaria meio dia de setup levou minutos.

---

📦 **Projeto disponível no GitHub**

Todo o código está no repositório, incluindo os arquivos `.kiro/` para você ver exatamente como o fluxo funciona:

👉 [github.com/seu-usuario/kiro-tasks-api]

Para fazer o deploy na sua conta AWS:

```bash
git clone https://github.com/seu-usuario/kiro-tasks-api
cd kiro-tasks-api/cdk
pip install -r ../requirements-dev.txt
npm install -g aws-cdk
cdk bootstrap && cdk deploy
```

---

🤔 **Vale a pena adotar?**

O Kiro brilha em times AWS-first. A Delta Airlines reportou crescimento de **1.948%** na adoção interna em 6 meses — e o principal motivo foi que o spec-driven development eliminou o ciclo interminável de "vibe coding": prompts aleatórios, iterações sem fim, decisões perdidas.

Para equipes heterogêneas ou que usam outras clouds, ferramentas como Cursor ainda fazem mais sentido. O Kiro e o Cursor podem coexistir: use Kiro para serviços AWS de longa vida, e seu editor favorito para prototipagem rápida.

O que mais me impressionou foi simples: pela primeira vez, a documentação e os testes nasceram junto com o código — não como dívida técnica a pagar depois.

---

Você já testou o Kiro? Me conta nos comentários 👇

#AWS #Kiro #AgenticAI #DesenvolvimentoDeSoftware #Serverless #CloudComputing #DevTools #IAGenerativa #PythonBrasil
