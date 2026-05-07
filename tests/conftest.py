"""
conftest.py — Configuração global do pytest para o kiro-tasks-api.

Adiciona o diretório raiz do projeto ao sys.path para que o módulo
`lambda` possa ser importado como `lambda.handler` nos testes,
mesmo sendo `lambda` uma palavra reservada do Python.
"""
import sys
import os

# Garante que o diretório raiz do projeto está no path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
