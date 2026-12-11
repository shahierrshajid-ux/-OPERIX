# OPERIX — Business Operating System

## Run locally

```powershell
python -m pip install -r requirements.txt
python -m streamlit run operix.py
```

## Analytics
The Analytics & Reports area includes interactive Plotly charts for monthly revenue, product revenue, sales pipeline, top clients, task status, team completion rates, client portfolio and client priority. Charts are based on recorded workspace data; empty charts appear until relevant records are added.

## AI assistant
OPERIX includes an AI chat assistant powered by the OpenAI API. It sends aggregate business metrics only; it excludes client names, email addresses, phone numbers and free-text notes. Configure `OPENAI_API_KEY` as an environment variable locally or as a Streamlit Community Cloud secret. Optional model override: `OPENAI_MODEL` (defaults to `gpt-4o-mini`).

For Streamlit Community Cloud, add to App settings → Secrets:

```toml
OPENAI_API_KEY = "your-api-key"
OPENAI_MODEL = "gpt-4o-mini"
```

Never commit API keys to GitHub. The AI assistant is disabled until a key is configured. API usage may incur charges under the API provider's terms.

## Included modules
- Business overview, employee directory, clients, sales and tasks
- Interactive analytics and CSV exports
- AI assistant for aggregate business analysis
- Notifications and workspace settings

## Deployment and data safety
This is a single-workspace app. Before using it for real company data or exposing it publicly, add authentication, access controls, tenant isolation and a managed persistent database with backups. SQLite on ephemeral cloud hosting may not reliably retain records across restarts or redeployments.
