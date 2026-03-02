🧾 Automação de Processamento de Notas Fiscais

[![Docker Hub](https://img.shields.io/badge/dockerhub-wiliamamorim%2Fautomacao--notas-blue?logo=docker)](https://hub.docker.com/r/wiliamamorim/automacao-notas)
![Python](https://img.shields.io/badge/python-3.11-blue?logo=python)
![Status](https://img.shields.io/badge/status-active-success)
![License](https://img.shields.io/badge/license-MIT-green)

Sistema desenvolvido em Python para automação do processamento de notas fiscais em PDF, com extração de dados estruturados, geração de arquivos Excel e exportação em JSON.

O projeto foi desenvolvido seguindo princípios de arquitetura modular, separação de responsabilidades e containerização com Docker.

🚀 Funcionalidades

📄 Leitura automática de PDFs

🔎 Extração estruturada de dados

📊 Geração de planilha Excel

🧾 Exportação em JSON

🗂 Organização automática por data

📝 Logging estruturado por execução

🐳 Execução containerizada com Docker

💻 Execução via CLI ou GUI

🏗 Arquitetura do Projeto

O projeto segue uma estrutura modular organizada por camadas:
```
automacao_notas_fiscais/
│
├── app/
│   ├── application.py        # Orquestração principal
│   ├── core/                 # Configurações e logging
│   ├── interface/            # CLI e GUI
│   ├── services/             # Regras de negócio
│   └── utils/                # Utilitários
│
├── data/
│   ├── input/                # PDFs de entrada
│   ├── processed/            # Excel gerado
│   ├── output/               # JSON gerado
│   └── logs/                 # Logs por data
```

🔹 Camadas

interface → Ponto de entrada (CLI ou GUI)

application → Coordena o fluxo da automação

services → Processamento e regras de negócio

core → Configurações e logging

utils → Funções auxiliares

▶️ Execução Local
```
🔹 Modo CLI
python -m app.interface.cli

🔹 Modo GUI
python -m app.interface.gui
```

🐳 Execução com Docker
```
Build da imagem
docker build -t automacao-notas .
Executar container
docker run --rm -v "$(Get-Location)/data:/app/data" automacao-notas

A imagem executa por padrão o modo CLI.
```

🐳 Imagem no Docker Hub
```
Imagem disponível em:
docker pull wiliamamorim/automacao-notas
Execução:
docker run --rm -v "$(pwd)/data:/app/data" wiliamamorim/automacao-notas
```

📝 Estrutura de Logs

Os logs são organizados automaticamente por:
```
data/logs/
  └── Mês/
      └── diaXX/
          └── execucao.log
```
Inclui níveis:

INFO

WARNING

ERROR

🧪 Exemplo de Log
```
INFO - Início da automação
INFO - Extraindo informações dos PDFs
INFO - Gerando Excel
INFO - Automação finalizada com sucesso
```
🧠 Tecnologias Utilizadas
- Python 3.11
- pdfplumber
- pandas
- openpyxl
- logging
- Docker

🎯 Objetivo do Projeto

Demonstrar:

Arquitetura limpa em Python

Separação de responsabilidades

Boas práticas de logging

Organização de estrutura escalável

Containerização com Docker

Projeto pronto para produção


📌 Possíveis Evoluções Futuras

Integração com banco de dados

Integração com API externa

Pipeline CI/CD

Deploy em ambiente cloud

Monitoramento estruturado

