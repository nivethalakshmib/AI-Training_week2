# Proposal 1: Support Ticket Triage

| Numeric target | Build time | Business value |
|---|---|---|
| **Macro-F1 ≥ 0.85** | 3 weeks | High: Touches every ticket, every day. |

## Problem
Support agents read and route every incoming ticket by hand. This delays the first response and sends some tickets to the wrong team. The system must assign each ticket to one of 8 teams as soon as it arrives.

## Approach
TF-IDF features with logistic regression.

**Why:** Routing is a single-label text classification task. A linear model is cheap, fast, explainable and a strong baseline. A transformer is tried only if this misses the target, because it costs more to train and serve.

## Data needed
10,000 past tickets with the team that finally resolved each one (at least 500 per team), exported from the helpdesk and stripped of personal details.

## Success metric
Macro-F1 ≥ 0.85. Newest 20% of tickets held out by date. Compared with a keyword-rule baseline.

## Build plan
- Week 1: export, clean, remove personal data
- Week 2: baseline, model, error analysis
- Week 3: API, confidence threshold, pilot

## Trade-offs
- Misses meaning that depends on word order or sarcasm
- Needs retraining when teams or products change
- Mixed-issue tickets get only one label

## Biggest risk
Inconsistent past labels. Mitigation: Manually audit 300 tickets before training and merge overlapping teams.

## Human in the loop
Exceptions only: Low-confidence tickets (below 0.60) go to a dispatcher, because a misrouted ticket delays the customer.

## Assumptions
- Ticket history is exportable and in English
- 8 teams, stable for the pilot
- One developer full time
- Legal allows internal use of ticket text
