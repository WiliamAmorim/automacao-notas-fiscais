# pip install pyinstaller                           biblioteca para gerar executável.
# pyinstaller --onefile --noconsole interface.py    comando para gerar o .exe que rode sem o prompt exibido
# pip install pdfplumber
# python -m venv venv
# venv\Scripts\activate


import os
from app.services.invoice_processador import processar_pasta
from app.services.json_generator import exportar_json
import app.core.config
from app.core.config import PASTA_INPUT, PASTA_PROCESSADOS, PASTA_OUTPUT
from app.utils.data_utils import obter_pastas_do_dia
from app.services.excel_writer import gerar_excel
import logging

def run():

    logging.info("-----------------------------------------------")
    logging.info("Início da automação")

    try:
        logging.info("Obtendo data atual (utils_datas.py)")
        pasta_pdfs_base = PASTA_INPUT
        pasta_processados_base = PASTA_PROCESSADOS

        caminho_pdfs, nome_mes, nome_dia = obter_pastas_do_dia(pasta_pdfs_base)
        logging.info("Etapa realizada com sucesso!")

    except Exception as e:
        logging.error(f"Erro ao obter data: {e}")
        return

    if not os.path.exists(caminho_pdfs):
        logging.warning(f"Pasta do dia não encontrada: {caminho_pdfs}")
        logging.info("Automação encerrada sem processamento de arquivos.")
        return

    try:
        logging.info("Extraindo informações dos PDFs (processador.py)")
        dados = processar_pasta(caminho_pdfs)
        logging.info("Etapa realizada com sucesso!")
    except Exception as e:
        logging.error(f"Erro ao processar PDFs: {e}")
        return

    try:
        logging.info("Gerando JSON (exportador.py)")
        exportar_json(dados)
        logging.info("Etapa realizada com sucesso!")
    except Exception as e:
        logging.error(f"Erro ao gerar JSON: {e}")
        return



    if not dados:
        logging.warning("Nenhum PDF encontrado.")
        return

    try:
        logging.info("Gerando Excel (excel_writer.py)")

        caminho_saida = os.path.join(pasta_processados_base, nome_mes, nome_dia)
        os.makedirs(caminho_saida, exist_ok=True)

        caminho_excel = os.path.join(caminho_saida, "notas_processadas.xlsx")

        gerar_excel(dados, caminho_excel)

        logging.info("Excel gerado com sucesso!")
    except Exception as e:
        logging.error(f"Erro ao gerar Excel: {e}")
        return

    logging.info("Automação finalizada com sucesso!")
    
if __name__ == "__main__":
    main()

