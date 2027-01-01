# Data Pilot — Análise Inteligente de Dados com Agentes de IA

Projeto desenvolvido para o desafio final da trilha Python / Dados da DIO (Digital Innovation One): um painel de vendas em Python com preparação de dados em `pandas`, métricas calculadas por código, visualização com Streamlit/Plotly e agente conversacional via OpenRouter com *tool calling*.

## Estrutura do repositório

- `data/sales.csv`: base sintética de vendas com colunas de tempo, produto/categoria, cliente/cidade, canal, quantidade, preço unitário e status misto (`concluido` / `cancelado`), incluindo registro duplicado proposital para validar a limpeza.
- `src/prep.py`: função `preparar_base()` com verificação de colunas obrigatórias, remoção de ausências críticas e duplicidades por `order_id`, conversão de datas, padronização de `status`, cálculo de `receita` e exportação em CSV (`;` e `,`).
- `.env.example`: modelo de variáveis de ambiente (`OPENROUTER_API_KEY`, `OPENROUTER_MODEL`).
- `.gitignore`: evita versionar segredos (`.env`) e arquivos temporários (`__pycache__`, `*.pyc`).

## Checklist de dados aplicado

- **Colunas:** validação das colunas essenciais antes de processar.
- **Tipos:** conversão de datas (`datetime`) e valores numéricos (`quantity`, `unit_price`, `receita`).
- **Ausências:** descarte de linhas sem chaves/valores críticos.
- **Duplicidades:** deduplicação por `order_id` antes de calcular métricas.
- **Status:** normalização de caixa/acentos para separar pedidos concluídos e cancelados.

## Métricas previstas

- Receita total (apenas pedidos concluídos)
- Total de pedidos concluídos
- Ticket médio
- Clientes únicos
- Taxa de cancelamento
- Melhoria planejada: receita média por cliente e recorte por cidade/categoria

## Configuração e observações

1. Copie `.env.example` para `.env` e preencha `OPENROUTER_API_KEY` (não envie o `.env` ao GitHub).
2. Como o arquivo original do dataset não constava nos anexos da tela do projeto no momento da entrega, foi utilizada uma base sintética com o mesmo esquema para validar o pipeline e cumprir o prazo.
3. Prints do painel e do chat podem ser adicionados em `prints/` em uma atualização posterior.
