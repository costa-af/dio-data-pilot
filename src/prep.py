import pandas as pd

def preparar_base(caminho_entrada="data/sales.csv", caminho_saida="data/sales_limpo.csv"):
    df = pd.read_csv(caminho_entrada)
    # Checklist: colunas, tipos, ausências e duplicidades
    esperadas = {"order_id", "data", "category", "customer_id", "quantity", "unit_price", "status"}
    faltando = esperadas - set(df.columns)
    if faltando:
        raise ValueError(f"Colunas ausentes: {faltando}")

    df = df.dropna(subset=["order_id", "data", "quantity", "unit_price", "status"]).copy()
    df = df.drop_duplicates(subset=["order_id"]).copy()
    df["data"] = pd.to_datetime(df["data"], errors="coerce")
    df["status"] = df["status"].astype(str).str.strip().str.lower().str.replace("í", "i", regex=False)
    df["receita"] = df["quantity"].astype(float) * df["unit_price"].astype(float)
    df["mes"] = df["data"].dt.to_period("M").astype(str)

    df.to_csv(caminho_saida, sep=";", decimal=",", index=False)
    return pd.read_csv(caminho_saida, sep=";", decimal=",")
