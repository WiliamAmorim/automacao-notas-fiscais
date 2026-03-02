# Imagem base
FROM python:3.11-slim

# Diretório dentro do container
WORKDIR /app

# Copia apenas requirements primeiro (melhora cache)
COPY requirements.txt .

# Instala dependências
RUN pip install --no-cache-dir -r requirements.txt

# Copia o restante do projeto
COPY . .

# Comando padrão: executa CLI
CMD ["python", "-m", "app.interface.cli"]