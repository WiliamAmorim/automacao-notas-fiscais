import logging
import os
from datetime import datetime
from app.core.config import PASTA_LOGS

MESES = {
    1: "Janeiro",
    2: "Fevereiro",
    3: "Março",
    4: "Abril",
    5: "Maio",
    6: "Junho",
    7: "Julho",
    8: "Agosto",
    9: "Setembro",
    10: "Outubro",
    11: "Novembro",
    12: "Dezembro",
}

def configurar_logger():

    hoje = datetime.now()

    nome_mes = MESES[hoje.month]
    nome_dia = f"dia{hoje.day:02d}"

    pasta_log = os.path.join(PASTA_LOGS, nome_mes, nome_dia)
    os.makedirs(pasta_log, exist_ok=True)

    caminho_log = os.path.join(pasta_log, "execucao.log")

    logging.basicConfig(
        filename=caminho_log,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%H:%M:%S",
        encoding="utf-8"
    )

    return logging
