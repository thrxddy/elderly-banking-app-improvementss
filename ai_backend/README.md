# SeniorBank AI backend (demo)

This folder adds a Python FastAPI service alongside the existing React + TypeScript + Vite frontend.

## Requirements

- Python 3.10+
- pip

## Run locally (Windows PowerShell)

```powershell
cd ai_backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

On macOS/Linux, activate with `source .venv/bin/activate`.

Open:
- Health check: http://127.0.0.1:8000/health
- Interactive API docs: http://127.0.0.1:8000/docs

## Endpoints

### POST /api/ai/fraud-check

Example request:

```json
{
  "amount": 85000,
  "hour": 2,
  "day_of_week": 5,
  "transaction_type": "sent"
}
```

Returns an experimental risk score, level and plain-language reasons.

### POST /api/ai/spending-insights

Example request:

```json
{
  "transactions": [
    {"category": "Utilities", "amount": 1240},
    {"category": "Groceries", "amount": 2300},
    {"category": "Utilities", "amount": 850}
  ]
}
```

Returns category totals, percentages and a short summary.

## Frontend connection

The Vite frontend runs at http://localhost:5173. The API currently allows that origin through CORS. Use the API base URL `http://127.0.0.1:8000` in frontend development.

## Important safety limitations

- The Isolation Forest is fitted on generated synthetic data so the demo works without downloading a dataset.
- Its score is not validated against real fraud labels, and must not be described as accurate fraud detection.
- The spending endpoint summarizes only the data sent to it; it does not store transactions.
- This is an educational prototype, not a production banking service. Do not send real customer data, credentials, card details, PINs, OTPs or account numbers.
- Never use this score by itself to approve, deny, freeze or delay a real payment. A real deployment needs representative audited data, privacy controls, authentication, authorization, monitoring, human review and security testing.
