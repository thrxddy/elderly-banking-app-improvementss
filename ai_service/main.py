from __future__ import annotations
from typing import Literal
import os
import numpy as np
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sklearn.ensemble import IsolationForest

app = FastAPI(title="SeniorBank AI Service", description="Educational transaction anomaly screening prototype.", version="1.0.0")
origins = [x.strip() for x in os.getenv("SENIORBANK_FRONTEND_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["Content-Type"])

CATEGORIES = {"utilities": 0, "groceries": 1, "healthcare": 2, "transfer": 3, "shopping": 4, "other": 5}

def features(amount, hour, category, transaction_type, new_payee, failed_attempts, location_change):
    return [float(np.log1p(amount)), float(hour), float(CATEGORIES.get(category.lower(), 5)), float(transaction_type == "credit"), float(new_payee), float(failed_attempts), float(location_change)]

def training_data():
    rng = np.random.default_rng(42)
    typical = [900, 650, 1400, 2500, 1800, 1100]
    rows = []
    for _ in range(2500):
        cat = int(rng.integers(0, 6))
        amount = float(rng.lognormal(np.log(typical[cat]), 0.65))
        hour = int(np.clip(rng.normal(13, 3.8), 0, 23))
        rows.append([np.log1p(amount), hour, cat, int(rng.random() < .18), int(rng.random() < .035), int(rng.choice([0, 1, 2], p=[.985, .012, .003])), int(rng.random() < .025)])
    return np.asarray(rows, dtype=float)

data = training_data()
model = IsolationForest(n_estimators=250, contamination=.05, random_state=42).fit(data)
baseline_scores = model.decision_function(data)
high_cutoff = float(np.quantile(baseline_scores, .05))
review_cutoff = float(np.quantile(baseline_scores, .15))

class TransactionInput(BaseModel):
    amount: float = Field(gt=0, le=10_000_000)
    hour: int = Field(ge=0, le=23)
    category: str = Field(default="other", max_length=40)
    transaction_type: Literal["debit", "credit"] = "debit"
    new_payee: bool = False
    failed_attempts: int = Field(default=0, ge=0, le=10)
    location_change: bool = False

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "SeniorBank AI", "model": "IsolationForest"}

@app.post("/api/analyze-transaction")
def analyze_transaction(tx: TransactionInput):
    score = float(model.decision_function(np.asarray([features(**tx.model_dump())], dtype=float))[0])
    percentile = float(np.mean(baseline_scores <= score) * 100)
    risk_score = int(round(np.clip(100 - percentile, 0, 100)))
    level = "high" if score < high_cutoff else "review" if score < review_cutoff else "low"
    reasons = []
    if tx.amount >= 50000: reasons.append("The transaction amount is large for this demo baseline.")
    if tx.new_payee: reasons.append("The recipient is marked as new.")
    if tx.failed_attempts: reasons.append("There were failed attempts before this transaction.")
    if tx.location_change: reasons.append("The transaction is marked as coming from a new location.")
    if tx.hour < 5 or tx.hour > 22: reasons.append("The transaction time is outside common daytime hours.")
    if not reasons: reasons.append("No individual warning signal was supplied; the model compared this transaction with its synthetic baseline.")
    messages = {"low": "No strong anomaly was detected by the demo model.", "review": "This transaction differs from the demo model's usual pattern. Please review it.", "high": "This transaction looks unusual compared with the demo baseline. Verify it before proceeding."}
    return {"risk_score": risk_score, "risk_level": level, "model": "IsolationForest", "message": messages[level], "reasons": reasons, "disclaimer": "Educational prototype only. Never use this score alone to approve, decline, freeze, or block a real transaction."}
