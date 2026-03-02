import pdfplumber
import re

def extrair_nota(caminho_pdf):
    dados = {}
    produtos = []

    with pdfplumber.open(caminho_pdf) as pdf:
        for pagina in pdf.pages:
            texto = pagina.extract_text()
            print(texto)
            print("-----------------------------------------------------------")

            if not dados:
                dados["CNPJ"] = re.search(r'\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}', texto)
                dados["CNPJ"] = dados["CNPJ"].group() if dados["CNPJ"] else None

                dados["Data Emissão"] = re.search(r'\d{2}/\d{2}/\d{4}', texto)
                dados["Data Emissão"] = dados["Data Emissão"].group() if dados["Data Emissão"] else None

                match = re.search(r'VALOR TOTAL DA NOTA FISCAL\s+(?:\d+\.\d+\s+){0,4}(\d+\.\d{2})',texto,re.IGNORECASE)
                dados["Valor Total Nota"] = match.group(1) if match else None

                match = re.search(r'N[°º]\s*NOTA.*?(\d{4,})\s+DANFE', texto, re.IGNORECASE | re.DOTALL)
                dados["Numero Nota"] = match.group(1) if match else None
                
            tabelas = pagina.extract_tables()

            for tabela in tabelas:
                for linha in tabela:
                    if linha and linha[0] and linha[0].isdigit():
                        produtos.append({
                            "cod_prod": linha[0],
                            "descricao": linha[1],
                            "quant": linha[6],
                            "valor_unit": linha[7],
                            "valor_total": linha[8]
                        })

    return {
        "numero_nota": dados.get("Numero Nota"),
        "cnpj": dados.get("CNPJ"),
        "data_emissao": dados.get("Data Emissão"),
        "valor_total": dados.get("Valor Total Nota"),
        "produtos": produtos
    }
