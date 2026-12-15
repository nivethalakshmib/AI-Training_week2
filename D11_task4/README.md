# Task 2 — ML Project Proposals: Peer Review & Final Submission Package

A structured peer-review evaluation, feedback integration log, and final refined set of five enterprise Machine Learning project proposals, complete with a Python script to generate a publication-ready Word (`.docx`) deliverable.

---

## 📋 Overview

This repository contains the complete submission for **Task 2: Peer Review**, covering:
1. **Two Peer Review Forms** — Structured evaluations of *Support Ticket Triage* and *Card Fraud Detection* using the proposal quality checklist (3 key strengths + 3 actionable improvements each).
2. **Bonus Challenge** — Selection and justification of the strongest overall proposal (*Proposal 1: Support Ticket Triage*).
3. **Peer Feedback Change Log** — Traceable mapping of peer feedback received to concrete updates applied across all five proposals.
4. **Final Updated Proposals (1–5)** — Refined specifications incorporating calibration, cold-start handling, validation rules, and operational guardrails.

---

## 📊 Summary of Final Proposals

| # | Proposal | Core Approach | Numeric Target | Build Time | Business Value | Human-in-the-Loop |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Support Ticket Triage** | TF-IDF + Calibrated Logistic Regression | $\text{Macro-F1} \ge 0.85$ | 3 Weeks | High | Exceptions (`conf < 0.60` or multi-dept) |
| **2** | **Invoice Data Extraction** | OCR + LayoutLM + Arithmetic Validation | $\text{Field F1} \ge 0.90$ | 6 Weeks | Medium | Mandatory pre-payment approval |
| **3** | **Product Demand Forecasting** | Global LightGBM Regression | $\text{WAPE} \le 20\%$ | 5 Weeks | High | Exceptions (unusually large orders) |
| **4** | **HR Policy Q&A Assistant** | Version-Filtered RAG + Strict Citations | $\ge 90\%$ Cited Accuracy | 4 Weeks | Low | Exceptions (sensitive / low-similarity) |
| **5** | **Card Fraud Detection** | Gradient Boosted Trees + Legacy Rules | $\text{Recall @ 50\% Prec.} \ge 0.75$ | 8 Weeks | High | Mandatory analyst alert review |

---

## 📁 Repository Structure

```text
├── README.md                                     # Project documentation
├── requirements.txt                              # Python dependencies
├── generate_task2_doc.py                         # Script to build the formatted .docx deliverable
└── Task_2_Peer_Review_and_Final_Proposals.docx   # Generated final submission document