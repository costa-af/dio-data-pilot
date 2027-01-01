import json
import os
import requests
from dotenv import load_dotenv
from src.metrics import load_clean_data, resumo_metricas

load_dotenv()

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = os.getenv("OPENROUTER_MODEL", "openrouter/free")

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "obter_metricas_vendas",
            "description": (
                "Retorna receita total, pedidos concluídos, ticket médio, "
                "clientes únicos, taxa de cancelamento e receita média por cliente."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "description": "Categoria para filtrar ou 'Todas'."
                    }
                },
                "required": []
            }
        }
    }
]


def responder_pergunta(pergunta: str) -> str:
    api_key = os.getenv("OPENROUTER_API_KEY")
    df = load_clean_data()

    if not api_key:
        m = resumo_metricas(df)
        return (
            f"(Modo local sem chave OpenRouter) Receita total: R$ {m['receita_total']:.2f} | "
            f"Pedidos concluídos: {m['pedidos']} | Ticket médio: R$ {m['ticket_medio']:.2f} | "
            f"Clientes únicos: {m['clientes_unicos']} | Receita média/cliente: R$ {m['receita_media_por_cliente']:.2f} | "
            f"Cancelamento: {m['taxa_cancelamento_pct']:.2f}%"
        )

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    messages = [
        {
            "role": "system",
            "content": "Responda em português usando apenas os números retornados pelas ferramentas."
        },
        {"role": "user", "content": pergunta},
    ]
    payload = {"model": MODEL, "messages": messages, "tools": TOOLS}

    try:
        resp = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        msg = data["choices"][0]["message"]

        tool_calls = msg.get("tool_calls") or []
        if not tool_calls:
            return msg.get("content", "Sem resposta.")

        messages.append(msg)
        for call in tool_calls:
            args = json.loads(call["function"].get("arguments") or "{}")
            result = resumo_metricas(df, args.get("category"))
            messages.append({
                "role": "tool",
                "tool_call_id": call["id"],
                "content": json.dumps(result, ensure_ascii=False),
            })

        resp2 = requests.post(
            OPENROUTER_URL,
            headers=headers,
            json={"model": MODEL, "messages": messages},
            timeout=30,
        )
        resp2.raise_for_status()
        return resp2.json()["choices"][0]["message"].get("content", "")
    except Exception as exc:
        m = resumo_metricas(df)
        return (
            f"(Fallback local por erro na API: {exc}) Receita total: R$ {m['receita_total']:.2f} | "
            f"Pedidos concluídos: {m['pedidos']} | Ticket médio: R$ {m['ticket_medio']:.2f} | "
            f"Clientes únicos: {m['clientes_unicos']} | Receita média/cliente: R$ {m['receita_media_por_cliente']:.2f} | "
            f"Cancelamento: {m['taxa_cancelamento_pct']:.2f}%"
        )
