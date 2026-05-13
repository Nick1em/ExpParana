import streamlit as st

from dataSet import dados_tratados
from utils.processamento import limitar_texto 


dados = dados_tratados()
dados_PR = dados[dados["SG_UF_NCM"] == "PR"]


def formata_numero(value, prefix = ''):
    for unit in  ['', 'mil', 'milhões', 'bilhões', 'trilhões']:
        if value < 1000:
            return f'{prefix} {value:.2f} {unit}'
        value /=1000
    return f'{prefix} {value:.2f} trilhões'


#DataFrame exportação total por ano
exportacao_ano = (
    dados_PR.groupby("CO_ANO")["VL_FOB"]
    .sum()
    .reset_index()
)

#Dataframe Produtos mais exportados
top_prod_exp = (
    dados_PR.groupby("NO_NBM")["VL_FOB"]
    .sum()
    .reset_index()
    .sort_values(by="VL_FOB", ascending=False)
    .head(5)
)
top_prod_exp["NO_NBM_CURTO"] = top_prod_exp["NO_NBM"].apply(
    lambda x: limitar_texto(x,10)
)


dados_PR["Ano"] = dados_PR["data"].dt.year
dados_PR["Mes_num"] = dados_PR["data"].dt.month
dados_PR["Mes"] = dados_PR["data"].dt.month_name()
crescimento_exp = (
    dados_PR.groupby(["Ano", "Mes", "Mes_num"])["VL_FOB"]
    .sum()
    .reset_index()
    .sort_values(["Ano", "Mes_num"])
)