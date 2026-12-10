"""Rank synthetic subscription accounts by next-month churn risk."""

from functools import lru_cache
import json
import math

import numpy as np
import pandas as pd
from scipy.special import expit
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, brier_score_loss
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


HOLDOUT_START = pd.Timestamp("2025-07-01")
SCORING_DATE = pd.Timestamp("2025-12-01")
FEATURES = ("days_inactive", "usage_drop", "tickets_30d", "tenure_months", "annual_plan")
FEATURE_LABELS = (
    "Days inactive", "Usage decline", "Support ticket volume", "Shorter tenure", "Monthly plan",
)


def snapshots() -> pd.DataFrame:
    rng = np.random.default_rng(2026)
    snapshots = []
    active = pd.DataFrame(columns=["account", "tenure_months", "annual_plan", "mrr"])
    next_id = 1
    for month in pd.date_range("2024-01-01", SCORING_DATE, freq="MS"):
        count = 1600 if next_id == 1 else 115
        annual = rng.binomial(1, 0.39, count)
        new = pd.DataFrame({
            "account": [f"ACC-{number:05d}" for number in range(next_id, next_id + count)],
            "tenure_months": rng.integers(0, 24, count) if next_id == 1 else np.zeros(count, dtype=int),
            "annual_plan": annual,
            "mrr": rng.choice([39, 99, 249, 599], count, p=[0.40, 0.35, 0.20, 0.05]),
        })
        next_id += count
        active = pd.concat([active, new], ignore_index=True) if len(active) else new
        size = len(active)
        engagement = rng.normal(0, 1, size)
        active["days_inactive"] = np.clip(rng.poisson(5 * np.exp(0.48 * engagement)), 0, 30)
        active["usage_drop"] = np.clip(0.11 + 0.20 * engagement + rng.normal(0, 0.19, size), -0.6, 1)
        active["tickets_30d"] = rng.poisson(np.exp(-0.55 + 0.32 * engagement))
        active["month"] = month
        if month < SCORING_DATE:
            log_odds = (
                -4.35 + 0.14 * active["days_inactive"] + 3.05 * active["usage_drop"]
                + 0.39 * active["tickets_30d"] - 0.031 * active["tenure_months"]
                - 0.61 * active["annual_plan"]
            )
            active["churn"] = rng.binomial(1, expit(log_odds))
            snapshots.append(active.copy())
            active = active.loc[active["churn"].eq(0)].copy()
            active["tenure_months"] += 1
        else:
            active["churn"] = np.nan
            snapshots.append(active.copy())
    return pd.concat(snapshots, ignore_index=True)


def train(rows: pd.DataFrame):
    return make_pipeline(StandardScaler(), LogisticRegression(max_iter=250)).fit(
        rows[list(FEATURES)], rows["churn"].astype(int),
    )


@lru_cache(maxsize=1)
def fitted_demo():
    data = snapshots()
    labeled = data[data["month"] < SCORING_DATE]
    training = labeled[labeled["month"] < HOLDOUT_START]
    holdout = labeled[labeled["month"] >= HOLDOUT_START].copy()
    model = train(training)
    holdout["risk"] = model.predict_proba(holdout[list(FEATURES)])[:, 1]
    current = data[data["month"] == SCORING_DATE].copy()
    model = train(labeled)
    features = current[list(FEATURES)]
    current["risk"] = model.predict_proba(features)[:, 1]
    contributions = model[0].transform(features) * model[1].coef_[0]
    reason_index = contributions.argmax(axis=1)
    current["signal"] = [
        FEATURE_LABELS[index] if row[index] > 0 else "No above-average risk signal"
        for row, index in zip(contributions, reason_index)
    ]
    return holdout, current


def select_accounts(rows: pd.DataFrame, budget_pct: int, score: str) -> pd.DataFrame:
    capacity = math.ceil(len(rows) * budget_pct / 100)
    return rows.sort_values([score, "account"], ascending=[False, True]).head(capacity)


def evaluate(budget_pct: int = 10) -> dict:
    holdout, current = fitted_demo()
    selections = [
        select_accounts(month_rows, budget_pct, "risk")
        for _, month_rows in holdout.groupby("month", sort=True)
    ]
    selected = pd.concat(selections)
    label = holdout["churn"]
    precision = float(selected["churn"].mean())
    prevalence = float(label.mean())
    queue = select_accounts(current, budget_pct, "risk")
    return {
        "budget_pct": budget_pct,
        "holdout_start": HOLDOUT_START.strftime("%Y-%m"),
        "holdout_end": holdout["month"].max().strftime("%Y-%m"),
        "scoring_month": SCORING_DATE.strftime("%Y-%m"),
        "holdout_snapshots": len(holdout),
        "prevalence": prevalence,
        "average_precision": float(average_precision_score(label, holdout["risk"])),
        "inactivity_average_precision": float(average_precision_score(label, holdout["days_inactive"])),
        "brier_score": float(brier_score_loss(label, holdout["risk"])),
        "precision_at_budget": precision,
        "recall_at_budget": float(selected["churn"].sum() / label.sum()),
        "lift_at_budget": precision / prevalence,
        "current_accounts": len(current),
        "queue_mrr": int(queue["mrr"].sum()),
        "by_month": [
            {"month": month.strftime("%Y-%m"), "precision": float(rows["churn"].mean())}
            for month, rows in selected.groupby("month", sort=True)
        ],
        "queue": [
            {"account": row.account, "risk": round(row.risk, 4), "mrr": int(row.mrr),
             "plan": "Annual" if row.annual_plan else "Monthly", "signal": row.signal}
            for row in queue.itertuples()
        ],
    }


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--budget", type=int, choices=range(1, 31), metavar="1…30", default=10)
    args = parser.parse_args()
    print(json.dumps(evaluate(args.budget), indent=2))
