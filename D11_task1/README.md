# AI Project Proposal Portfolio

Five one-page AI/ML project proposals, a comparison summary, and a small Python
tool that checks them against a review checklist and generates the documents.

> These are sample planning proposals. No models have been trained: targets,
> build times and business values are estimates.

## Task 1: Revised proposals

| # | Proposal | Target | Read | Print |
|---|---|---|---|---|
| 1 | Support Ticket Triage | Macro-F1 ≥ 0.85 | [Markdown](docs/1-ticket-triage.md) | [PDF](docs/1-ticket-triage.pdf) |
| 2 | Invoice Data Extraction | Field-level F1 ≥ 0.90 | [Markdown](docs/2-invoice-extraction.md) | [PDF](docs/2-invoice-extraction.pdf) |
| 3 | Product Demand Forecasting | WAPE ≤ 20% | [Markdown](docs/3-demand-forecasting.md) | [PDF](docs/3-demand-forecasting.pdf) |
| 4 | HR Policy Q&A Assistant | Correct, cited answers ≥ 90% | [Markdown](docs/4-hr-policy-assistant.md) | [PDF](docs/4-hr-policy-assistant.pdf) |
| 5 | Card Fraud Detection | Recall at 50% precision ≥ 0.75 | [Markdown](docs/5-fraud-detection.md) | [PDF](docs/5-fraud-detection.pdf) |

## Task 2: Comparison summary

[One-page PDF](docs/comparison-summary.pdf) · [Markdown](docs/comparison-summary.md)

Includes the ranking, human-in-the-loop needs and the bonus Business value column.
**Build first: Support Ticket Triage.**

## Run it

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m pytest                 # checklist and one-page tests
python build.py                  # regenerate docs/
```

## How it works

```
data/proposals.json      single source of truth
proposal_kit/checker.py  review checklist
proposal_kit/markdown.py Markdown output
proposal_kit/pdf.py      one-page PDF layout
build.py                 check, then generate
tests/                   automated tests
```

Edit `data/proposals.json` and run `python build.py`. The build stops if a
checklist item is missing or a page overflows. The checker confirms that items
are present and well formed; judging their quality still needs a human review.