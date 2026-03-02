import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import PatternFill


def gerar_excel(dados, caminho_saida):

    notas_lista = []
    produtos_lista = []

    for nota in dados:
        notas_lista.append({
            "numero_nota": nota["numero_nota"],
            "cnpj": nota["cnpj"],
            "data_emissao": nota["data_emissao"],
            "valor_total": nota["valor_total"],
        })

        for prod in nota["produtos"]:
            produtos_lista.append({
                "numero_nota": nota["numero_nota"],
                "cod_prod": prod["cod_prod"],
                "descricao": prod["descricao"],
                "quant": prod["quant"],
                "valor_unit": prod["valor_unit"],
                "valor_total": prod["valor_total"],
            })

    df_notas = pd.DataFrame(notas_lista)
    df_produtos = pd.DataFrame(produtos_lista)

    # Escreve Excel
    with pd.ExcelWriter(caminho_saida, engine="openpyxl") as writer:
        df_notas.to_excel(writer, sheet_name="Notas", index=False)
        df_produtos.to_excel(writer, sheet_name="Produtos", index=False)

    # =============================
    # Aplicando formatação por nota
    # =============================

    wb = load_workbook(caminho_saida)
    ws = wb["Produtos"]

    cinza_claro = PatternFill(start_color="DDDDDD",
                               end_color="DDDDDD",
                               fill_type="solid")

    nota_atual = None
    usar_cinza = True  # começa cinza

    # Começa da linha 2 (linha 1 é cabeçalho)
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row):

        numero_nota = row[0].value  # primeira coluna

        # Se mudou o número da nota, alterna cor
        if numero_nota != nota_atual:
            usar_cinza = not usar_cinza
            nota_atual = numero_nota

        # Aplica cor se estiver no modo cinza
        if usar_cinza:
            for cell in row:
                cell.fill = cinza_claro

    wb.save(caminho_saida)
