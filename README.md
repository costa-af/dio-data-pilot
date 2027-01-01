# Data Pilot — Análise Inteligente de Dados com Agentes de IA

Projeto desenvolvido para o desafio final da trilha Python / Dados da DIO (Digital Innovation One): um painel de vendas em Python com preparação de dados em `pandas`, métricas calculadas por código, visualização com Streamlit/Plotly e agente conversacional via OpenRouter com *tool calling*.

## O que o Data Pilot faz e origem dos dados

- Lê uma base de vendas (`data/sales.csv`), executa limpeza e validação em `src/prep.py` e gera `data/sales_limpo.csv` (`;` e decimal `,`).
- Exibe métricas e gráfico mensal de receita (apenas pedidos concluídos) em um painel Streamlit com Plotly (`app.py`).
- Responde perguntas em português (`src/agent.py`) usando a mesma função de cálculo do painel (`src/metrics.py`), garantindo que os números do chat batam com os cards.
- **Origem dos dados:** como o arquivo original do dataset não constava nos anexos da tela do projeto no momento da entrega, foi utilizada uma base sintética com o mesmo esquema (datas, produto, categoria, cliente, cidade, canal, quantidade, preço unitário e status misto `concluido`/`cancelado`, além de uma duplicata proposital para validar a limpeza).

## Estrutura do repositório

- `data/sales.csv`: base sintética de entrada.
- `src/prep.py`: checklist e limpeza de dados (`preparar_base()`).
- `src/metrics.py`: carregamento da base limpa e cálculo das métricas.
- `src/agent.py`: integração com OpenRouter (*tool calling*) e fallback local seguro.
- `app.py`: interface Streamlit com abas **Painel** e **Conversar com os dados**.
- `prints/`: evidências de execução (`painel.png` e `chat.png`).
- `requirements.txt`: dependências do projeto.
- `.env.example` e `.gitignore`: configuração segura sem versionar o `.env`.

## Como instalar, configurar e rodar

1. Clone o repositório e instale as dependências:
   ```bash
   git clone [https://github.com/costa-af/dio-data-pilot.git](https://github.com/costa-af/dio-data-pilot.git)
   cd dio-data-pilot
   pip install -r requirements.txt
   ```
2. Copie `.env.example` para `.env` e preencha sua chave (opcional para teste local):
   ```env
   OPENROUTER_API_KEY=sua_chave_aqui
   OPENROUTER_MODEL=openrouter/free
   ```
3. Execute o app:
   ```bash
   streamlit run app.py
   ```

## Ferramentas do agente e melhoria aplicada

- **Ferramenta disponível (`obter_metricas_vendas`):** retorna receita total, pedidos concluídos, ticket médio, clientes únicos, taxa de cancelamento e receita média por cliente (com filtro opcional por `category`).
- **Melhoria escolhida:** inclusão da métrica **receita média por cliente** (além do fallback local em `src/agent.py` caso `OPENROUTER_API_KEY` não esteja configurada ou a API gratuita esteja indisponível).

## Evidências

- `prints/painel.png`: métricas calculadas e gráfico mensal de receita (pedidos concluídos), capturado via execução no Colab.
- `prints/chat.png`: pergunta respondida com os mesmos números do painel (executada em modo local sem chave OpenRouter para não expor credenciais, capturada via Colab).
