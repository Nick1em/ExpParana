import plotly.express as px

from utils.utils import exportacao_ano, top_prod_exp, crescimento_exp

grafico_exportacao_anos = px.bar(
    exportacao_ano,
    x="CO_ANO",
    y="VL_FOB",
    title="Total Exportado por ano no Paraná",
    color_discrete_sequence=[
        "#2B2C7A",
    ]
)

grafico_top_exp = px.bar(
    top_prod_exp,
    x="NO_NBM_CURTO",
    y="VL_FOB",
    title="TOP 5 Produtos mais exportados",
    hover_data=["NO_NBM"], #Mostrando o nome completo no hover,
    color_discrete_sequence=["#1f77b4"]
)

grafico_crescimento_exp = px.line(
    crescimento_exp,
    x="Mes",
    y="VL_FOB",
    color="Ano",
    title="Evolução Mensal das Exportações (PR)"
)
grafico_crescimento_exp.update_layout(
    xaxis=dict(
        categoryorder='array',
        categoryarray=[
            "January","February","March","April","May","June",
            "July","August","September","October","November","December"
        ]
    )
)