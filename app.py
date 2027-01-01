import plotly.express as px
import streamlit as st
from src.agent import responder_pergunta
from src.metrics import load_clean_data, receita_por_mes, resumo_metricas
from src.prep import preparar_base

st.set_page_config(page_title="Data Pilot", layout="wide")
st.title("Data Pilot — Painel e Chat de Vendas")

try:
    df = load_clean_data()
except Exception:
    df = preparar_base()

menu = st.sidebar.radio("Menu", ["Painel", "Conversar com os dados"])

if menu == "Painel":
    categorias = ["Todas"] + sorted(df["category"].dropna().unique().tolist())
    cat = st.selectbox("Categoria", categorias)
    m = resumo_metricas(df, cat)

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Receita Total", f"R$ {m['receita_total']:,.2f}")
    c2.metric("Pedidos Concluídos", m["pedidos"])
    c3.metric("Ticket Médio", f"R$ {m['ticket_medio']:,.2f}")
    c4.metric("Clientes Únicos", m["clientes_unicos"])
    c5.metric("Receita / Cliente", f"R$ {m['receita_media_por_cliente']:,.2f}")
    st.caption(f"Taxa de cancelamento geral: {m['taxa_cancelamento_pct']:.2f}%")

    df_mes = receita_por_mes(df, cat)
    fig = px.bar(df_mes, x="mes", y="receita", title="Receita Mensal (Pedidos Concluídos)")
    st.plotly_chart(fig, use_container_width=True)
else:
    pergunta = st.text_input(
        "Pergunte em português sobre as vendas",
        "Qual a receita total e o ticket médio?",
    )
    if st.button("Perguntar"):
        with st.spinner("Consultando ferramenta..."):
            resposta = responder_pergunta(pergunta)
        st.write(resposta)
