"""Serve all three portfolio demos on one local web server."""

import os
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from ai_analytics_copilot.analytics import EXAMPLES, answer
from customer_churn_intelligence.churn import evaluate
from enterprise_revenue_forecasting.forecast import SEGMENTS, forecast_segment


app = FastAPI(title="Shemal Dave · Analytics Portfolio", version="1.0")
web = Path(__file__).resolve().with_name("web")
app.mount("/assets", StaticFiles(directory=web), name="assets")


class Question(BaseModel):
    question: str = Field(min_length=1, max_length=400)


@app.get("/", include_in_schema=False)
@app.get("/copilot", include_in_schema=False)
@app.get("/forecast", include_in_schema=False)
@app.get("/churn", include_in_schema=False)
def home():
    return FileResponse(web / "index.html")


@app.get("/api/config")
def config():
    return {"examples": EXAMPLES, "segments": SEGMENTS, "model_enabled": bool(os.getenv("OPENAI_API_KEY"))}


@app.post("/api/copilot")
def copilot(question: Question):
    try:
        return answer(question.question)
    except ValueError as error:
        raise HTTPException(400, detail=str(error)) from error
    except RuntimeError as error:
        raise HTTPException(502, detail=str(error)) from error


@app.get("/api/forecast")
def forecast(
    segment: Literal["Starter", "Growth", "Enterprise"] = "Growth",
    scenario: int = Query(0, ge=-30, le=30),
):
    return forecast_segment(segment, scenario)


@app.get("/api/churn")
def churn(budget: int = Query(10, ge=1, le=30)):
    return evaluate(budget)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
