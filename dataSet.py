from utils.processamento import (
    carrega_dados,
    carrega_nbm_ncm,
    carrega_nbm,
    padronizando_colunas,
    merge_nbm_ncm,
    merge_nbm,
    cria_data
)

def dados_tratados():
    dados = carrega_dados()
    nbm_ncm = carrega_nbm_ncm()
    nbm_ncm = nbm_ncm.drop_duplicates(subset="CO_NCM") #tirando as duplicatas
    nbm = carrega_nbm()
    nbm = nbm.drop_duplicates(subset="CO_NBM")#tirando as duplicatas
    cria_data(dados)


    dados, nbm_ncm, nbm = padronizando_colunas(dados, nbm_ncm, nbm)


    dados = merge_nbm_ncm(dados,nbm_ncm)
    dados = merge_nbm(dados,nbm)

    #Deletei as colunas:
    dados = dados.drop(["CO_NBM","CO_VIA","CO_UNID","CO_URF","QT_ESTAT","KG_LIQUIDO"], axis=1)

    return dados


dados = dados_tratados()
##print(dados["data"].head(5))

#print (dados.head(5))

##