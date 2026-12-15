# Proposal 5: Card Fraud Detection

| Numeric target | Build time | Business value |
|---|---|---|
| **Recall at 50% precision ≥ 0.75** | 8 weeks | High: Cuts direct money loss. |

## Problem
Fraudulent card payments cause direct losses, and fixed rules block many genuine customers. The system must score each payment for fraud risk before approval.

## Approach
Gradient boosted trees on transaction and customer-history features, alongside the existing rules.

**Why:** Boosted trees work well on tabular data, score in milliseconds and can explain the main factors. Keeping the rules gives a safe fallback.

## Data needed
12 months of transactions with confirmed fraud labels, including at least 1,000 fraud cases.

## Success metric
Recall at 50% precision ≥ 0.75. Last 2 months held out by date, after chargeback labels have matured. p95 scoring time under 100 ms.

## Build plan
- Weeks 1-2: data access, security approval
- Weeks 3-4: history features
- Weeks 5-6: model and threshold tuning
- Weeks 7-8: real-time API, shadow run

## Trade-offs
- About 1 in 2 alerts will be a genuine payment
- Fraud patterns shift, so retraining is needed
- New fraud types may be missed

## Biggest risk
Very rare, delayed fraud labels. Mitigation: Use class weights, time-based splits and monthly retraining.

## Human in the loop
Mandatory: Analysts review flagged payments; the model never declines alone, because wrongly blocking a genuine customer is costly.

## Assumptions
- Labelled history exists and access is approved
- Two engineers, one of them for the real-time service
- Analysts can handle the alert volume
- 8 weeks ends at a shadow run, not full launch
