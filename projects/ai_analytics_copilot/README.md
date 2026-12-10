# AI Analytics Copilot

An operations leader can ask routine sales questions and see where an answer came from. The demo covers daily sales across Starter, Growth and Enterprise accounts during 2024–2025.

## Try it

From the [local dashboard](../#run-the-dashboard), choose **AI Analytics Copilot**. Start with any of these questions.

| Question | Example result |
| --- | --- |
| Show monthly revenue in 2025 | 12 observations, starting at **$266,380.38** in January |
| Compare gross margin by segment in 2025 | Three segments, with **62.88%** for Enterprise |
| How many orders did Enterprise have in 2024? | **3,276** orders |
| What was Starter revenue in 2025? | **$592,459.68** |

~~~sh
python -m ai_analytics_copilot.analytics "Show monthly revenue in 2025"
~~~

## How it works

1. A rule-based offline parser, or a configured OpenAI model, maps a question to a metric, grouping, year and segment.
2. The application validates the plan against a fixed set of metrics and dimensions. It builds the SQL from predefined expressions and passes filter values as parameters.
3. A query-only SQLite connection computes the result from the synthetic sales table. The dashboard displays the query, parameters and date window with the result.

Gross margin is the percentage of total revenue remaining after total cost. The supported groupings are a total, calendar month and segment. The sample data is generated in memory with a fixed seed. Each invocation starts with an independent question.

For optional model-backed parsing, set **OPENAI_API_KEY** in the server environment before starting the app. **OPENAI_MODEL** can override the default, **gpt-4o-mini**. Only the question and classification instructions go to the provider. The database and query results stay local. [Chat Completions API](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)

[Analytics implementation](analytics.py) · [Evaluation checks](../tests/test_projects.py)
