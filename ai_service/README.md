# SeniorBank AI Service

FastAPI + scikit-learn transaction anomaly screening demo. Run from the repository root:

    pip install -r ai_service/requirements.txt
    uvicorn ai_service.main:app --reload --port 8000

Health endpoint: GET /api/health
Analysis endpoint: POST /api/analyze-transaction

The model uses synthetic sample data and is for learning/demo purposes only, not real banking decisions.
