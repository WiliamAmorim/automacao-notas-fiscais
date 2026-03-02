import json
import os
from app.core.config import ARQUIVO_JSON, PASTA_OUTPUT

def exportar_json(dados):
    os.makedirs(PASTA_OUTPUT, exist_ok=True)

    with open(ARQUIVO_JSON, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

