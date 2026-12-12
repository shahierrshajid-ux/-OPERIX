# OPERIX — Multi-provider AI configuration

OPERIX can use multiple AI providers with automatic fallback. It tries Google Gemini first, then Groq, then OpenRouter. Providers without configured keys are skipped. If a request fails (for example, a rate limit or temporary outage), OPERIX tries the next configured provider.

## Streamlit Community Cloud secrets

In your app, open **Settings → Secrets** and add one or more of the following. Do not commit API keys to GitHub or paste them into chat.

```toml
GEMINI_API_KEY = "your-gemini-key"
GEMINI_MODEL = "gemini-2.5-flash"

GROQ_API_KEY = "your-groq-key"
GROQ_MODEL = "llama-3.3-70b-versatile"

OPENROUTER_API_KEY = "your-openrouter-key"
OPENROUTER_MODEL = "meta-llama/llama-3.3-70b-instruct:free"
```

Only configure providers you have access to. Model availability, free quotas, rate limits and terms can change by provider and account. A free model or tier is not guaranteed to remain available.

## Privacy

The AI assistant sends an aggregate operational summary (such as totals and status counts) plus the user's chat messages. It deliberately excludes customer names, email addresses, phone numbers and free-text notes from the business summary. Do not enter confidential or personally identifying information in AI prompts. Review each provider's data handling terms before enabling it for real company data.

## Run locally

```bash
python -m pip install -r requirements.txt
python -m streamlit run operix.py
```
