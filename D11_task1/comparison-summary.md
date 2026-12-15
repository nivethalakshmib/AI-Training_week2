# Comparison Summary

| Scenario | Approach | Data needed | Metric | Build time | Biggest risk | Business value |
|---|---|---|---|---|---|---|
| 1. Support Ticket Triage | TF-IDF features with logistic regression. | 10,000 labelled tickets | Macro-F1 ≥ 0.85 | 3 weeks | Inconsistent past labels | High |
| 2. Invoice Data Extraction | OCR followed by a pre-trained layout-aware extraction model, with arithmetic validation rules. | 1,000 labelled invoices | Field-level F1 ≥ 0.90 | 6 weeks | Low-quality scans | Medium |
| 3. Product Demand Forecasting | LightGBM regression with lag, calendar, price and promotion features. | 2 years of daily sales | WAPE ≤ 20% | 5 weeks | Stock-outs hide true demand | High |
| 4. HR Policy Q&A Assistant | Retrieval-augmented generation: search the policy documents, then an LLM answers only from the retrieved text and cites it. | 50 documents, 200 test Q&A | Correct, cited answers ≥ 90% | 4 weeks | Confident wrong answers | Low |
| 5. Card Fraud Detection | Gradient boosted trees on transaction and customer-history features, alongside the existing rules. | 12 months, 1,000+ fraud cases | Recall at 50% precision ≥ 0.75 | 8 weeks | Very rare, delayed fraud labels | High |

## Ranking: easiest to hardest

1. Ticket Triage: labels already exist and a simple model is enough (3 weeks).  
2. HR Assistant: no training needed, but answers must be checked by HR (4 weeks).  
3. Demand Forecasting: history exists, but stock-outs and promotions complicate it (5 weeks).  
4. Invoice Extraction: needs new labelling, OCR and a review screen (6 weeks).  
5. Fraud Detection: rare labels, real-time serving and security approval (8 weeks).  

## Human in the loop

- **Support Ticket Triage** (exceptions only): Low-confidence tickets (below 0.60) go to a dispatcher, because a misrouted ticket delays the customer.
- **Invoice Data Extraction** (mandatory): A finance user approves every invoice before payment, because one wrong digit can cause a wrong payment.
- **Product Demand Forecasting** (exceptions only): Planners approve unusually large orders, because a large over-order ties up money and creates waste.
- **HR Policy Q&A Assistant** (exceptions only): Sensitive or unanswered questions go to HR, because wrong advice on sensitive matters can harm an employee.
- **Card Fraud Detection** (mandatory): Analysts review flagged payments; the model never declines alone, because wrongly blocking a genuine customer is costly.

## Build first: Support Ticket Triage

Ticket Triage has High value, the shortest build (3 weeks), existing labels and a safe fallback to manual routing. Forecasting and Fraud are also High value but take longer and carry more data risk.

_Build times, targets and business values are planning estimates, not measured results._
