"""Forecast segment revenue and evaluate against an out-of-time baseline."""

import json

import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge


SEGMENTS = ("Starter", "Growth", "Enterprise")
HORIZON = 6
BASELINE = "Seasonal naive"
TREND = "Trend + seasonality"


def monthly_revenue() -> pd.DataFrame:
    rng = np.random.default_rng(2025)
    months = pd.date_range("2020-01-01", "2025-12-01", freq="MS")
    time = np.arange(len(months))
    season = np.array([-0.12, -0.08, -0.02, 0.00, 0.01, -0.03, -0.06, -0.04, 0.00, 0.07, 0.12, 0.19])
    return pd.DataFrame({
        segment: np.round(
            (level + growth * time) * (1 + seasonal * season[months.month - 1])
            + rng.normal(0, level * 0.025, size=len(time)), 2
        )
        for segment, level, growth, seasonal in zip(
            SEGMENTS, (83000, 185000, 285000), (350, 1750, 2950), (0.9, 1.1, 1.4)
        )
    }, index=months)


def design(time: np.ndarray) -> np.ndarray:
    month_indicators = np.eye(12)[time % 12]
    return np.column_stack((time / 12, month_indicators))


def predict(history: pd.Series, horizon: int, method: str) -> np.ndarray:
    if method == BASELINE:
        return np.resize(history.iloc[-12:].to_numpy(), horizon)
    if method != TREND:
        raise ValueError("Unknown forecast method.")
    split = len(history)
    time = np.arange(split + horizon)
    features = design(time)
    model = Ridge(alpha=0.25).fit(features[:split], history)
    return np.clip(model.predict(features[split:]), 0, None)


def rolling_errors(history: pd.Series, method: str) -> np.ndarray:
    return np.array([
        history.iloc[origin:origin + HORIZON].to_numpy()
        - predict(history.iloc[:origin], HORIZON, method)
        for origin in range(30, len(history) - HORIZON + 1, 3)
    ])


def wape(actual: np.ndarray, predicted: np.ndarray) -> float:
    return float(np.abs(actual - predicted).sum() / np.abs(actual).sum())


def forecast_segment(segment: str, scenario_pct: float = 0) -> dict:
    series = monthly_revenue()[segment]
    development = series.iloc[:-HORIZON]
    holdout = series.iloc[-HORIZON:]
    errors = {method: rolling_errors(development, method) for method in (BASELINE, TREND)}
    validation_mae = {method: float(np.abs(residuals).mean()) for method, residuals in errors.items()}
    selected = min(validation_mae, key=validation_mae.get)
    baseline = predict(development, HORIZON, BASELINE)
    fitted = predict(development, HORIZON, selected)
    future = predict(series, HORIZON, selected)
    residual_low, residual_high = np.quantile(errors[selected], [0.1, 0.9], axis=0)
    dates = pd.date_range(series.index[-1] + pd.offsets.MonthBegin(), periods=HORIZON, freq="MS")
    multiplier = 1 + scenario_pct / 100
    return {
        "segment": segment,
        "method": selected,
        "scenario_pct": scenario_pct,
        "validation_mae": validation_mae,
        "folds": len(errors[selected]),
        "holdout_wape": wape(holdout.to_numpy(), fitted),
        "baseline_wape": wape(holdout.to_numpy(), baseline),
        "history": [
            {"month": month.strftime("%Y-%m"), "actual": round(float(value), 2)}
            for month, value in series.iloc[-24:].items()
        ],
        "holdout": [
            {"month": month.strftime("%Y-%m"), "actual": round(float(actual), 2),
             "estimate": round(float(estimate), 2), "baseline": round(float(benchmark), 2)}
            for month, actual, estimate, benchmark in zip(holdout.index, holdout, fitted, baseline)
        ],
        "forecast": [
            {"month": month.strftime("%Y-%m"), "base": round(float(estimate), 2),
             "scenario": round(float(estimate * multiplier), 2),
             "low": round(float(max(0, estimate + low) * multiplier), 2),
             "high": round(float(max(0, estimate + high) * multiplier), 2)}
            for month, estimate, low, high in zip(dates, future, residual_low, residual_high)
        ],
    }


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--segment", choices=SEGMENTS, default="Growth")
    parser.add_argument("--scenario", type=int, choices=range(-30, 31), metavar="-30…30", default=0)
    args = parser.parse_args()
    print(json.dumps(forecast_segment(args.segment, args.scenario), indent=2))
