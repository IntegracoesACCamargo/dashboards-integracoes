import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Digibee", layout="wide")

st.title("📈Dashboard de Consumo - DIGIBEE")

# --- FUNÇÃO DE CARREGAMENTO DE DADOS COM CACHE ---
# @st.cache_data melhora a performance, evitando recarregar os dados a cada interação.
@st.cache_data
def carregar_dados():
    try:
        df = pd.read_csv('data/accamargo_relatorio_de_consumo_2025-10-10.csv')
        df['Data'] = pd.to_datetime(df['Timestamp']) # Converte a coluna 'Data' para o tipo data
        return df
    except FileNotFoundError:
        st.error("Arquivo 'data/accamargo_relatorio_de_consumo_2025-10-10.csv' não encontrado. Verifique o caminho e o nome do arquivo.")
        return pd.DataFrame() # Retorna um DataFrame vazio em caso de erro

df = carregar_dados()

if not df.empty:
    # --- SIDEBAR PARA FILTROS ---
    st.sidebar.header("Filtros")
    
    # Opção para selecionar todos os pipelines
    pipelines_disponiveis = sorted(df['Pipeline'].unique())
    selecionar_todos = st.sidebar.checkbox("Selecionar todos os pipelines", value=True)

    # Define a seleção padrão com base na checkbox
    default_selection = pipelines_disponiveis if selecionar_todos else []

    # Filtro por Pipeline (multiselect)
    pipelines_selecionados = st.sidebar.multiselect(
        "Selecione o(s) Pipeline(s):",
        options=pipelines_disponiveis,
        default=default_selection
    )

    # Filtro por Projeto
    projetos_disponiveis = sorted(df['Project'].unique())
    selecionar_todos_projetos = st.sidebar.checkbox("Selecionar todos os projetos", value=True)

    default_selection_projetos = projetos_disponiveis if selecionar_todos_projetos else []

    projetos_selecionados = st.sidebar.multiselect(
        "Selecione o(s) Projeto(s):",
        options=projetos_disponiveis,
        default=default_selection_projetos
    )

    # Filtro por Ambiente
    status_disponiveis = df['Environment'].unique()
    status_selecionado = st.sidebar.multiselect(
        "Selecione o Ambiente:",
        options=status_disponiveis,
        default=status_disponiveis
    )

    # Aplicando os filtros ao DataFrame
    df_filtrado = df[
        df['Pipeline'].isin(pipelines_selecionados) &
        df['Project'].isin(projetos_selecionados) &
        df['Environment'].isin(status_selecionado) 
    ]

    # --- DASHBOARD PRINCIPAL ---

    # KPIs (Métricas Chave)
    total_consumo = int(df_filtrado['Total'].sum())
    consumo_medio = round(df_filtrado['Total'].mean(), 2)
    pipelines_ativos = len(df_filtrado['Pipeline'].unique())

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Consumo Total", f"{total_consumo:,}".replace(",", "."))
    with col2:
        st.metric("Consumo Médio por Execução", f"{consumo_medio:,}".replace(",", "."))
    with col3:
        st.metric("Pipelines Ativos", pipelines_ativos)

    st.markdown("---")

    # --- GRÁFICOS ---
    col_graf1, col_graf2 = st.columns(2)

    with col_graf1:
        # Gráfico de Barras: Consumo total por Pipeline
        consumo_por_pipeline = df_filtrado.groupby('Pipeline')['Total'].sum().sort_values(ascending=False)
        fig_bar = px.bar(consumo_por_pipeline, x=consumo_por_pipeline.index, y='Total', title='Consumo Total por Pipeline', text_auto=True)
        st.plotly_chart(fig_bar, use_container_width=True)

    with col_graf2:
        # Gráfico de Pizza: Distribuição de consumo por Project
        consumo_por_tipo = df_filtrado.groupby('Project')['Total'].sum()
        fig_pie = px.pie(consumo_por_tipo, values='Total', names=consumo_por_tipo.index, title='Distribuição de Consumo por Projeto', hole=.3)
        st.plotly_chart(fig_pie, use_container_width=True)

    # Tabela com dados filtrados
    st.header("Dados Detalhados")
    st.dataframe(df_filtrado)
