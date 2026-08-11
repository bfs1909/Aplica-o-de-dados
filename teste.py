# Teste de leitura do arquivo CSV
# abrir comandos streamlit run test.py

#import pandas as pd

#dados = {
#    "Nome": ["Ana", "João", "Maria", "Pedro", "Paulo"],
#    "Idade": [25, 30, 28, 35, 40],
#    "Cidade": ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Brasília", "Salvador"]
#}

#df = pd.DataFrame(dados)

#df.to_csv("Clientes.csv", index=False)

# =========================================================================================

# LEITURA DO ARQUIVO CSV

import pandas as pd
dados = pd.read_csv("dados_50.csv")
# print(dados)

# =========================================================================================

# Criando as classificações das colunas do arquivo CSV

classificacoes = {
    "id": "PUBLICO",
    "Nome": "PUBLICO",
    "CPF": "PUBLICO",
    "Idade": "PUBLICO",
    "Cidade": "PUBLICO",
    "Email": "PRIVADO",
    "Historico_Medico": "SENSIVEL",
    "Numero_Conta": "PRIVADO",
    "Profissao": "PUBLICO"
}

#=========================================================================================

#Analise das colunas

resultado =[]

for coluna in dados.columns:
    tipo = classificacoes.get(coluna, "NAO_CLASSIFICADO")
    resultado.append({
        "Campo": coluna,
        "Classificação": tipo,
        "Quantidade": dados[coluna].notna().sum()
    })

df_resultado = pd.DataFrame(resultado)

# print(df_resultado)

# Colocar a quantidade de registros não nulos para cada coluna no arquivo CSV de saída
#=========================================================================================

#Calculo dos Campos

quantidade_publicos = (
    df_resultado["Classificação"] == "PUBLICO"
).sum()


quantidade_privados = (
    df_resultado["Classificação"] == "PRIVADO"
).sum()


quantidade_sensiveis = (
    df_resultado["Classificação"] == "SENSIVEL"
).sum()

# print(f"Quantidade de campos públicos: {quantidade_publicos}")
# print(f"Quantidade de campos privados: {quantidade_privados}")
# print(f"Quantidade de campos sensíveis: {quantidade_sensiveis}")

#=========================================================================================

# Criando interface 

import pandas as pd 
import streamlit as st

st.set_page_config(
    page_title="Classifiacador de Dados",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 Classificador de Dados")

dados = pd.read_csv("dados_50.csv")

classificacao = {
    "id": "PUBLICO",
    "Nome": "PUBLICO",
    "CPF": "PUBLICO",
    "Idade": "PUBLICO",
    "Cidade": "PUBLICO",
    "Email": "PRIVADO",
    "Historico_Medico": "SENSIVEL",
    "Numero_Conta": "PRIVADO",
    "Profissao": "PUBLICO"
}
resultado = []

for coluna in dados.columns:
    tipo = classificacao.get(coluna, "NAO_CLASSIFICADO")
    resultado.append({
        "Campo": coluna,
        "Classificação": tipo,
        "Quantidade": dados[coluna].notna().sum()
    })

df_resultado = pd.DataFrame(resultado)

st.subheader("Dados Arquivados")

publicos = df_resultado[df_resultado["Classificação"] == "PUBLICO"]
privados = df_resultado[df_resultado["Classificação"] == "PRIVADO"]
sensiveis = df_resultado[df_resultado["Classificação"] == "SENSIVEL"]
nao_classificados = (
    df_resultado[df_resultado["Classificação"] == "NAO_CLASSIFICADO"]
).sum()

co11, co12, co13, co14 = st.columns(4)

co11.metric("Dados Públicos", len(publicos))
co12.metric("Dados Privados", len(privados))
co13.metric("Dados Sensíveis", len(sensiveis))  
co14.metric("Não Classificados", len(nao_classificados))

st.subheader("Classificação dos Dados")

st.dataframe(
    df_resultado,
    use_container_width=True 
)

