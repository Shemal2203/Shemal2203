# Customer Churn Intelligence

A customer success team can call only a fraction of its subscriber base each month. This demo ranks active accounts by the probability they will cancel before the next monthly snapshot and shows how the outreach limit affects historical precision and recall.

## Try it

From the [local dashboard](../#run-the-dashboard), choose **Churn Intelligence**. Set the contact capacity between 1% and 30% of active accounts. Review top risk signals and export the complete queue.

~~~sh
python -m customer_churn_intelligence.churn --budget 10
~~~

## Evaluation

The synthetic data simulates new subscriptions, plan type, activity, support tickets and cancellations from January 2024 through December 2025. The feature set includes inactivity, usage decline, ticket volume, tenure and annual-plan status. Features describe only information available at the snapshot date.

A standardized logistic regression trains on snapshots through June 2025 and is evaluated on monthly snapshots from July to November. Each holdout month receives its own outreach budget. The model refits through November to score the December cohort. Account IDs and monthly recurring revenue support selection and reporting outside the model. An account that remains active can appear in multiple monthly snapshots.

| Measure | Fixed-seed demo |
| --- | ---: |
| Holdout account-month snapshots | 9,755 |
| Holdout churn rate | 5.3% |
| Average precision | 36.3% |
| Average precision using inactivity alone | 23.3% |
| Precision at 10% contact capacity | 26.7% |
| Churners captured at 10% capacity | 50.7% |
| Lift over the holdout churn rate | 5.06× |

The top risk signal is the largest positive contribution in the logistic model for an account. It describes what influenced the score. Measuring how many cancellations outreach prevents would require a separate intervention experiment.

[Churn implementation](churn.py) · [Evaluation checks](../tests/test_projects.py)
