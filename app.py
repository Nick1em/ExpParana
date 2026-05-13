import streamlit as st
import pandas as pd
import plotly.express as px

from dataSet import dados_tratados
from utils.utils import formata_numero
from graficos import grafico_exportacao_anos, grafico_top_exp, grafico_crescimento_exp

#Carregando dados
dados = dados_tratados()

#Filtrando apenas o Paraná
dados_PR = dados[dados["SG_UF_NCM"] == "PR"]
st.set_page_config(layout='wide')
st.title("Análise das exportações no Paraná 2020-2026")

##Criando abas
aba1, aba2, = st.tabs([ "Análise","Dataset"])

##ABA1
with aba1:
    coluna1, coluna2 = st.columns(2)
    with coluna1:
        st.metric("Valor Total Exportado", formata_numero(dados_PR["VL_FOB"].sum(), "R$") )

    with coluna2:
        st.plotly_chart(grafico_exportacao_anos)

    with coluna1:
        st.plotly_chart(grafico_top_exp)

    with coluna2:
        st.plotly_chart(grafico_crescimento_exp)  


##ABA2
with aba2:
    st.subheader("Prévia de dados")
    st.dataframe(dados_tratados())

