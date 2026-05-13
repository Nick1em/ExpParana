import pandas as pd

def carrega_dados():
    dados = pd.read_csv('dados/exportacoes_parana.csv',sep=";", encoding="utf-8-sig")

    return dados


##DIMINUINDO OD NOMES DA COLUNA NO_NBM
def limitar_texto(texto, limite=30):
    if len(texto) <= limite:
        return texto

    texto_cortado = texto[:limite]

    if " " in texto_cortado:
        texto_cortado = texto_cortado.rsplit(" ",1)[0]
    return texto_cortado + "..."

##Caregando dados da tabela NBM_NCM
def carrega_nbm_ncm ():
    df = pd.read_csv('dados/NBM_NCM.csv',sep=";", encoding="latin1")
    return df

##Caregando dados da tabela NBM
def carrega_nbm ():
    df = pd.read_csv('dados/NBM.csv',sep=";", encoding="latin1")
    return df

##Padronizando as colunas com strings para evitar erros
def padronizando_colunas(dados,nbm_ncm,nbm):
    dados["CO_NCM"] = dados["CO_NCM"].astype(str).str.strip()
    nbm_ncm["CO_NCM"] = nbm_ncm["CO_NCM"].astype(str).str.strip()
    nbm_ncm["CO_NBM"] = nbm_ncm["CO_NBM"].astype(str).str.strip()
    nbm["CO_NBM"] = nbm["CO_NBM"].astype(str).str.strip()
    return dados, nbm_ncm, nbm


#Juntando as tabelas através de daods iguias udando merge
def merge_nbm_ncm(dados,nbm_ncm):
    dados = dados.merge(nbm_ncm,on="CO_NCM", how="left")
    return dados

def merge_nbm(dados,nbm):
    dados = dados.merge(nbm, on="CO_NBM", how="left")
    return dados

##JUNTANDO A TABELA CO_ANO e CO_MES PARA CRIAR A COLUNA DATA
def cria_data(dados):
    dados["CO_ANO"] = dados["CO_ANO"].astype(int)
    dados["CO_MES"] = dados["CO_MES"].astype(int)

    dados["data"] = pd.to_datetime(
        dados["CO_ANO"].astype(str) + "-" +
        dados["CO_MES"].astype(str).str.zfill(2) + "-01"
    )

    return dados

#dados = carrega_dados()

#print(dados.columns.tolist()) 