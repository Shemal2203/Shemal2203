# Analytics portfolio

Three runnable projects by Shemal Dave, PhD. Each starts with a decision a business team needs to make and shows the underlying data, logic and evaluation.

| Project | What you can try | Implementation |
| --- | --- | --- |
| [AI Analytics Copilot](ai_analytics_copilot/) | Ask about revenue, orders or gross margin and inspect the SQL and filters behind the answer. | Python, SQLite, optional OpenAI |
| [Enterprise Revenue Forecasting](enterprise_revenue_forecasting/) | Compare six-month outlooks across segments, adjust a scenario and inspect holdout error. | NumPy, pandas, scikit-learn |
| [Customer Churn Intelligence](customer_churn_intelligence/) | Set a contact budget, check historical lift and export a ranked retention queue. | pandas, scikit-learn |

## Run the dashboard

Use Python 3.12. The demo generates its own synthetic data and runs locally without an account or API key.

~~~sh
git clone https://github.com/Shemal2203/Shemal2203.git
cd Shemal2203/projects
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
~~~

Open [the dashboard](http://127.0.0.1:8000) in your browser. [The API documentation](http://127.0.0.1:8000/docs) appears while the server is running. The project pages also include individual command-line examples.

## Reproduce the checks

~~~sh
python -m unittest discover -s tests -v
~~~

The forecast and churn datasets are generated independently so each can model the behavior relevant to its decision. The sample metrics on the project pages come from those fixed-seed demos.
