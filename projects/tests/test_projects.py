import json
import math
import unittest
from unittest.mock import patch

from ai_analytics_copilot import analytics
from customer_churn_intelligence import churn
from enterprise_revenue_forecasting import forecast


class CopilotTest(unittest.TestCase):
    def test_monthly_and_total_reconcile(self):
        with patch.dict("os.environ", {"OPENAI_API_KEY": ""}):
            monthly = analytics.answer("Show monthly revenue in 2025")
            total = analytics.answer("Show total revenue in 2025")
        self.assertEqual(len(monthly["rows"]), 12)
        self.assertEqual(monthly["parameters"], ["2025-01-01", "2026-01-01"])
        self.assertAlmostEqual(sum(row["value"] for row in monthly["rows"]), total["rows"][0]["value"])

    def test_unsupported_scope_rejected(self):
        for question in ("Revenue in Canada", "Revenue in 2026", "Revenue by year",
                         "Revenue and orders in 2025", "Forecast revenue in 2025"):
            with self.subTest(question=question), self.assertRaises(ValueError):
                analytics.offline_intent(question)

    @patch.dict("os.environ", {"OPENAI_API_KEY": "test-key"})
    @patch.object(analytics, "urlopen")
    def test_model_plan_is_validated_before_execution(self, urlopen):
        response = urlopen.return_value.__enter__.return_value
        plan = {"metric": "orders", "view": "total", "year": 2024, "segment": "Enterprise"}
        response.read.return_value = json.dumps({"choices": [{"message": {"content": json.dumps(plan)}}]})
        answer = analytics.answer("Enterprise order count during 2024")
        self.assertEqual(answer["rows"][0]["value"], 3276)
        body = json.loads(urlopen.call_args.args[0].data)
        self.assertEqual(body["messages"][-1]["content"], "Enterprise order count during 2024")
        self.assertNotIn("3276", str(body))
        plan["segment"] = "Unknown"
        response.read.return_value = json.dumps({"choices": [{"message": {"content": json.dumps(plan)}}]})
        with self.assertRaises(ValueError):
            analytics.answer("Enterprise order count during 2024")


class ForecastTest(unittest.TestCase):
    def test_holdout_and_scenario(self):
        base = forecast.forecast_segment("Growth")
        scenario = forecast.forecast_segment("Growth", -10)
        self.assertEqual(base["holdout"][0]["month"], "2025-07")
        self.assertEqual(base["forecast"][0]["month"], "2026-01")
        self.assertEqual(base["forecast"][-1]["month"], "2026-06")
        self.assertLess(base["holdout_wape"], base["baseline_wape"])
        self.assertAlmostEqual(scenario["forecast"][0]["scenario"], base["forecast"][0]["base"] * .9, delta=.01)
        self.assertEqual(scenario["holdout_wape"], base["holdout_wape"])
        self.assertTrue(all(row["low"] <= row["high"] for row in scenario["forecast"]))


class ChurnTest(unittest.TestCase):
    def test_capacity_and_temporal_cutoff(self):
        low = churn.evaluate(5)
        high = churn.evaluate(20)
        self.assertEqual(low["holdout_end"], "2025-11")
        self.assertEqual(high["scoring_month"], "2025-12")
        self.assertEqual(len(high["queue"]), math.ceil(high["current_accounts"] * .2))
        self.assertGreater(high["recall_at_budget"], low["recall_at_budget"])
        self.assertGreater(low["precision_at_budget"], high["precision_at_budget"])
        self.assertGreater(high["average_precision"], high["inactivity_average_precision"])
        self.assertTrue(all("churn" not in row for row in high["queue"]))
        self.assertEqual([r["risk"] for r in high["queue"]], sorted(
            (r["risk"] for r in high["queue"]), reverse=True,
        ))
