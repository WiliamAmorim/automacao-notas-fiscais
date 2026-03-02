from pathlib import Path

# Diretório base do projeto
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Pasta principal de dados
DATA_DIR = BASE_DIR / "data"

# Subpastas
PASTA_INPUT = DATA_DIR / "input"
PASTA_PROCESSADOS = DATA_DIR / "processed"
PASTA_OUTPUT = DATA_DIR / "output"
PASTA_LOGS = DATA_DIR / "logs"

# Arquivos específicos
ARQUIVO_JSON = PASTA_OUTPUT / "notas.json"
