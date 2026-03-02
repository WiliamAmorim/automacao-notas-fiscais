from datetime import datetime
import os
from app.core.config import PASTA_INPUT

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

def obter_pastas_do_dia(base_path):
    hoje = datetime.now()

    nome_mes = MESES[hoje.month]
    nome_dia = f"dia{hoje.day:02d}"

    caminho = os.path.join(PASTA_INPUT, nome_mes, nome_dia)

    return caminho, nome_mes, nome_dia
