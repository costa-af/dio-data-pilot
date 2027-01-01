import pandas as pd


def load_clean_data(path: str = "data/sales_limpo.csv") -> pd.DataFrame:
    df = pd.read_csv(path, sep=";", decimal=",")
    df["data"] = pd.to_datetime(df["data"], errors="coerce")
    return df


def completed_orders(df: pd.DataFrame, category: str | None = None) -> pd.DataFrame:
    out = df[df["status"] == "concluido"]
    if category and category != "Todas":
        out = out[out["category"] == category]
    return out


def resumo_metricas(df: pd.DataFrame, category: str | None = None) -> dict:
    total_pedidos_geral = len(df)
    cancelados = (df["status"] == "cancelado").sum()
    taxa_cancelamento = (cancelados / total_pedidos_geral * 100) if total_pedidos_geral else 0.0

    comp = completed_orders(df, category)
    receita_total = float(comp["receita"].sum())
    pedidos = int(len(comp))
    ticket_medio = float(comp["receita"].mean()) if pedidos else 0.0
    clientes_unicos = int(comp["customer_id"].nunique())
    receita_media_por_cliente = float(receita_total / clientes_unicos) if clientes_unicos else 0.0

    return {
        "receita_total": round(receita_total, 2),
        "pedidos": pedidos,
        "ticket_medio": round(ticket_medio, 2),
        "clientes_unicos": clientes_unicos,
        "taxa_cancelamento_pct": round(taxa_cancelamento, 2),
        "receita_media_por_cliente": round(receita_media_por_cliente, 2),
    }


def receita_por_mes(df: pd.DataFrame, category: str | None = None) -> pd.DataFrame:
    comp = completed_orders(df, category)
    return comp.groupby("mes", as_index=False)["receita"].sum().sort_values("mes")
