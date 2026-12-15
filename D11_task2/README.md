# ML Project Proposals

Five one-page proposals, each with a numeric target and stated assumptions.

| # | Proposal | Target |
|---|----------|--------|
| 1 | [Tanglish Support-Ticket Triage](proposals/01_code_mixed_ticket_triage.md) | macro-F1 > 0.85 |
| 2 | [Offline Paddy Leaf-Disease Detector](proposals/02_paddy_leaf_disease_mobile.md) | top-1 accuracy >= 92% |
| 3 | [Day-Ahead Campus Electricity Forecast](proposals/03_campus_energy_forecast.md) | MAPE < 8% |
| 4 | [Real-Time Mobile-Payment Fraud Scoring](proposals/04_upi_fraud_detection.md) | PR-AUC > 0.70 |
| 5 | [Semantic Resume-to-Job Matching](proposals/05_job_resume_matching.md) | Recall@10 >= 0.85 and NDCG@10 >= 0.70 |

## Check them

```bash
python tools/check_proposals.py proposals/ --readme
```
