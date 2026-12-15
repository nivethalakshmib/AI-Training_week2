# Q&A preparation

## The decision framework used

Start with the simplest option and move up only when it cannot meet the target:
Fixed rules → Classical ML → Pre-trained deep learning → LLM.

At each step ask: Is there data for it? Can it meet the target? Are cost, speed and explainability acceptable? What happens when it is wrong?

## 1. Support Ticket Triage

**Why not just use an LLM?**  
An LLM can classify tickets, but we have 10,000 labelled examples and a fixed set of 8 teams. A small model is cheaper, faster and easier to explain. I would compare an LLM if we missed the target.

**How will you know it works?**  
Macro-F1 on the newest 20% of tickets must reach 0.85 and beat keyword rules. Then a pilot tracks how often dispatchers change the team.

## 2. Invoice Data Extraction

**Why not just use an LLM?**  
A multimodal LLM is a real alternative. I chose a layout model because it runs on our own hardware, gives a predictable output for 5 fixed fields and has no per-page API fee. I would test both on the same 200 invoices.

**How will you know it works?**  
Field-level F1 of at least 0.90 on 200 unseen invoices, including new vendors. In the pilot we count how many fields finance corrects.

## 3. Product Demand Forecasting

**Why not just use an LLM?**  
This is numeric forecasting over thousands of product-store series. An LLM is not designed for it, costs more and is harder to backtest. LightGBM uses price, promotion and calendar signals directly.

**How will you know it works?**  
A rolling backtest over six 14-day periods must give WAPE of 20% or lower and beat same-day-last-week. After launch we track WAPE weekly.

## 4. HR Policy Q&A Assistant

**Why not just use an LLM?**  
Here we do use an LLM, but not on its own. Alone it does not know our policies and cannot cite them. Retrieval gives it the current text, and it refuses when nothing relevant is found.

**How will you know it works?**  
HR scores 200 real questions; 90% must be correct with the right citation. After launch we sample answers every week and collect feedback.

## 5. Card Fraud Detection

**Why not just use an LLM?**  
Each payment must be scored in under 100 ms from tabular data. Boosted trees do that cheaply and show the main factors. An LLM is slower, costlier and harder to audit for this job.

**How will you know it works?**  
Recall of at least 0.75 at 50% precision on the last 2 months, then a shadow run beside the current rules before it affects any customer.
