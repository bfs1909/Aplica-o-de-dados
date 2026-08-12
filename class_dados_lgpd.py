#classificador_dados/
#│
#├── app.py
#├── dados.csv
#└── classificacao.py

import sys
from pathlib import Path

import pandas as pd

caminho_arquivo = Path(__file__).resolve().parent / "Dados_CSV" / "dados_50.csv"


def normalizar_nome_coluna(coluna: str) -> str:
    return coluna.strip().lower().replace(" ", "_").replace("-", "_")


def classificar_dados(df: pd.DataFrame) -> pd.DataFrame:
    classificacao = {
        "id": "PUBLICO",
        "nome": "PUBLICO",
        "idade": "PUBLICO",
        "cidade": "PUBLICO",
        "profissao": "PUBLICO",
        "email": "PRIVADO",
        "cpf": "PRIVADO",
        "numero_conta": "PRIVADO",
        "historico_medico": "SENSIVEL",
    }

    resultado = []
    for coluna in df.columns:
        chave = normalizar_nome_coluna(coluna)
        tipo = classificacao.get(chave, "NAO_CLASSIFICADO")
        nulos = int(df[coluna].isna().sum())
        resultado.append({
            "Campo": coluna,
            "Classificação": tipo,
            "Quantidade": int(df[coluna].notna().sum()),
            "Valores nulos": nulos,
        })

    return pd.DataFrame(resultado)


def calcular_resumo(df_resultado: pd.DataFrame, df_original: pd.DataFrame) -> dict:
    quantidade_publicos = int((df_resultado["Classificação"] == "PUBLICO").sum())
    quantidade_privados = int((df_resultado["Classificação"] == "PRIVADO").sum())
    quantidade_sensiveis = int((df_resultado["Classificação"] == "SENSIVEL").sum())
    quantidade_nao_classificados = int((df_resultado["Classificação"] == "NAO_CLASSIFICADO").sum())
    total_dados_nulos = int(df_original.isna().sum().sum())

    return {
        "PUBLICOS": quantidade_publicos,
        "PRIVADOS": quantidade_privados,
        "SENSIVEIS": quantidade_sensiveis,
        "NAO_CLASSIFICADOS": quantidade_nao_classificados + total_dados_nulos,
        "DADOS_NULOS": total_dados_nulos,
    }


def mostrar_resumo_terminal(df_resultado: pd.DataFrame, df_original: pd.DataFrame) -> None:
    resumo = calcular_resumo(df_resultado, df_original)

    print(df_resultado.to_string(index=False))
    print(f"\nTotal de campos públicos: {resumo['PUBLICOS']}")
    print(f"Total de campos privados: {resumo['PRIVADOS']}")
    print(f"Total de campos sensíveis: {resumo['SENSIVEIS']}")
    print(f"Total de campos não classificados: {resumo['NAO_CLASSIFICADOS']}")
    print(f"Total de dados nulos na tabela: {resumo['DADOS_NULOS']}")


def app() -> None:
    import streamlit as st

    st.set_page_config(
        page_title="Classificador de Dados",
        page_icon="🔐",
        layout="wide",
    )

    st.title("Classificador de Dados Pessoais")

    dados = pd.read_csv(caminho_arquivo)
    df_resultado = classificar_dados(dados)

    st.subheader("Resumo")

    resumo = calcular_resumo(df_resultado, dados)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Públicos", resumo["PUBLICOS"])
    col2.metric("Privados", resumo["PRIVADOS"])
    col3.metric("Sensíveis", resumo["SENSIVEIS"])
    col4.metric("Não classificados", resumo["NAO_CLASSIFICADOS"])

    st.subheader("Classificação dos dados")
    st.dataframe(df_resultado, width="stretch")


if __name__ == "__main__":
    if "streamlit" in sys.modules:
        app()
    else:
        dados = pd.read_csv(caminho_arquivo)
        df_resultado = classificar_dados(dados)
        mostrar_resumo_terminal(df_resultado, dados)
