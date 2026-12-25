# AI Agentic IT Support Assistant

A safety-first IT support assistant built with Python, FastAPI, SQLite and LangChain-compatible LLM integration. It classifies common IT issues, retrieves troubleshooting guidance, runs **read-only predefined checks**, and places sensitive actions behind explicit human approval.

## Features
- REST API for support requests and conversation history
- SQLite persistence for tickets, messages and approval requests
- Knowledge-base retrieval for network, DNS, Wi-Fi and disk issues
- Safe diagnostic tools (read-only; no shell execution)
- Approval workflow for proposed changes
- Optional OpenAI-compatible LLM through LangChain; deterministic fallback works without an API key
- Automated tests and GitHub Actions

## Run locally
Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs.

## Example
```bash
curl -X POST http://127.0.0.1:8000/tickets \
  -H "Content-Type: application/json" \
  -d '{"user":"demo","message":"I cannot access websites but Wi-Fi is connected"}'
```

## Optional LLM
Copy `.env.example` to `.env` and set `OPENAI_API_KEY` and optionally `OPENAI_MODEL`. Without credentials, the app uses a transparent rule-based response path. Never commit API keys.

## Safety model
The assistant does not run arbitrary commands, change settings, reset passwords, or modify devices. Diagnostic functions return simulated/demo-safe checks. Any future state-changing action must be represented as a pending approval and only executed by a separately authorized implementation after approval.

## Tests
```bash
pytest -q
```

## Project structure
- `app/main.py`: FastAPI endpoints
- `app/agent.py`: request orchestration and optional LLM
- `app/knowledge.py`: local retrieval knowledge base
- `app/tools.py`: safe diagnostic tools and approval policy
- `app/db.py`: SQLite persistence
- `tests/`: automated tests

## Current scope and limitations
This is a portfolio prototype. Diagnostics are simulated and do not inspect the visitor's actual computer. LLM answers can be incorrect; verify guidance before acting. No model training is required for this agent workflow: it uses retrieval plus optional inference from a configured LLM API.