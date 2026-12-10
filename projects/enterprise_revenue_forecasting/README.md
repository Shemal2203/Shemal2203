# Enterprise Revenue Forecasting

A finance team needs a six-month revenue outlook by business segment and a way to test what a planning adjustment would mean for the forecast. This demo uses 72 months of synthetic revenue from January 2020 through December 2025.

## Try it

From the [local dashboard](../#run-the-dashboard), choose **Revenue Forecasting**. Select a segment and enter a planning adjustment from −30% to +30%. The adjustment applies to all six forecast months and the displayed range. Use the CSV export to take the scenario into a spreadsheet.

~~~sh
python -m enterprise_revenue_forecasting.forecast --segment Growth --scenario -10
~~~

## Evaluation

Each segment compares a seasonal naive forecast, which repeats the prior year's monthly values, with a regularized model with a linear trend and month-of-year effects. The lowest six-month error on 11 expanding-window validation folds selects the model. The final six months of 2025 are held out from selection. WAPE is total absolute error divided by total actual revenue.

| Segment | Selected model | Holdout WAPE | Seasonal naive WAPE |
| --- | --- | ---: | ---: |
| Starter | Trend + seasonality | 1.7% | 4.3% |
| Growth | Trend + seasonality | 2.3% | 7.4% |
| Enterprise | Trend + seasonality | 2.1% | 4.5% |

After evaluation, the selected model refits on all 72 observed months and predicts January–June 2026. The planning band uses the 10th and 90th percentiles of signed validation residuals at each forecast horizon. The 11 overlapping folds provide a small sample for these empirical ranges. The scenario represents an explicit planning assumption and leaves the backtest measures intact.

[Forecasting implementation](forecast.py) · [Evaluation checks](../tests/test_projects.py)
