import os
from app.services.pdf_extrator import extrair_nota
from app.core.config import PASTA_INPUT
"""
def processar_pasta():
    notas = []

    for arquivo in os.listdir(PASTA_PDFS):
        if arquivo.lower().endswith(".pdf"):
            caminho = os.path.join(PASTA_PDFS, arquivo)
            print(f"Processando: {arquivo}")

            nota = extrair_nota(caminho)
            notas.append(nota)

    return notas
"""

def processar_pasta(caminho_pasta):
    import logging
    resultados = []

    for arquivo in os.listdir(caminho_pasta):
        if arquivo.lower().endswith(".pdf"):
            caminho_pdf = os.path.join(caminho_pasta, arquivo)

            try:
                logging.info(f"Processando arquivo: {arquivo}")
                dados = extrair_nota(caminho_pdf)

                if dados:
                    resultados.append(dados)

            except Exception as e:
                logging.error(f"Erro ao processar {arquivo}: {e}")

    return resultados

