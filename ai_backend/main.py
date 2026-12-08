"""SeniorBank AI demo API.

This service provides experimental anomaly scoring for synthetic/demo transactions.
It is not a bank-grade fraud detector and must not authorize or block real payments.
"""
from __future__ import annotations

from typing import Literal

import numpy as np
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sklearn.ensemble import IsolationForest

app = FastAPI(
    title="SeniorBank AI API",
    description="Educational AI endpoints for transaction anomaly scoring and spending summaries.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

# Synthetic baseline data is used only to make the demo runnable immediately.
# Replace it with properly governed, representative training data before any real use.
_rng = np.random.default_rng(42)
_demo_baseline = np.column_stack(
    [
        _rng.lognormal(mean=6.5, sigma=0.8, size=1200),  # amount in INR
        _rng.integers(0, 24, size=1200),                 # hour of day
        _rng.integers(0, 7, size=1200),                  # day of week
    ]
)
_fraud_model = IsolationForest(
    n_estimators=150,
    contamination=0.04,
    random_state=42,
)
_fraud_model.fit(_demo_baseline)


class TransactionInput(BaseModel):
    amount: float = Field(gt=0, le=10_000_000, description="Transaction amount in INR")
    hour: int = Field(ge=0, le=23)
    day_of_week: int = Field(ge=0, le=6)
    transaction_type: Literal["sent", "received"] = "sent"


class SpendingItem(BaseModel):
    category: str = Field(min_length=1, max_length=60)
    amount: float = Field(ge=0)


class SpendingInput(BaseModel):
    transactions: list[SpendingItem] = Field(min_length=1, max_length=500)


@app.get("/health")
def health():
    return {"status": "ok", "service": "seniorbank-ai", "model": "synthetic-demo-isolation-forest"}


@app.post("/api/ai/fraud-check")
def fraud_check(payload: TransactionInput):
    """Return an experimental anomaly score; never treat it as proof of fraud."""
    features = np.array([[payload.amount, payload.hour, payload.day_of_week]])
    anomaly = float(-_fraud_model.decision_function(features)[0])
    # Map the model's anomaly value into an easy-to-read demo score.
    risk_score = int(np.clip(50 + anomaly * 35, 0, 100))
    level = "high" if risk_score >= 75 else "medium" if risk_score >= 50 else "low"
    reasons = []
    if payload.amount >= 50000:
        reasons.append("The amount is unusually large for this demo profile.")
    if payload.hour <= 4:
        reasons.append("The transaction time is unusual for this demo profile.")
    if not reasons:
        reasons.append("No simple amount or time warning was triggered.")
    return {
        "risk_score": risk_score,
        "risk_level": level,
        "anomaly_score": round(anomaly, 4),
        "reasons": reasons,
        "disclaimer": "Experimental score from synthetic data. It is not a fraud determination or payment authorization.",
    }


@app.post("/api/ai/spending-insights")
def spending_insights(payload: SpendingInput):
    totals: dict[str, float] = {}
    for item in payload.transactions:
        totals[item.category] = totals.get(item.category, 0.0) + item.amount

    total = round(sum(totals.values()), 2)
    largest_category = max(totals, key=totals.get)
    shares = {
        category: round((amount / total) * 100, 1) if total else 0
        for category, amount in totals.items()
    }
    return {
        "total_spending": total,
        "category_totals": {key: round(value, 2) for key, value in totals.items()},
        "category_percentages": shares,
        "largest_category": largest_category,
        "summary": f"Your largest spending category in this sample is {largest_category}.",
        "disclaimer": "This summary describes only the transactions supplied in this request.",
    }
