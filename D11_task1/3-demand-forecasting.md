# Proposal 3: Product Demand Forecasting

| Numeric target | Build time | Business value |
|---|---|---|
| **WAPE ≤ 20%** | 5 weeks | High: Directly reduces lost sales and waste. |

## Problem
Store managers order stock from experience. This leads to empty shelves for some products and waste for others. The system must forecast daily unit sales per product and store for the next 14 days.

## Approach
LightGBM regression with lag, calendar, price and promotion features.

**Why:** One global model learns across many products, handles promotions and holidays, and trains quickly. It is simpler to run than deep learning forecasters.

## Data needed
At least 2 years of daily sales per product and store, plus price, promotion, holiday and stock-out records.

## Success metric
WAPE ≤ 20%. Rolling backtest over the last 6 periods of 14 days. Must also beat the same-day-last-week baseline.

## Build plan
- Week 1: data audit and stock-out flags
- Week 2: baselines
- Weeks 3-4: features, model, backtest
- Week 5: daily job and dashboard

## Trade-offs
- Weak for new products with no history
- Cannot foresee sudden events
- The 20% target may not hold for slow sellers

## Biggest risk
Stock-outs hide true demand. Mitigation: Flag stock-out days and exclude them from training.

## Human in the loop
Exceptions only: Planners approve unusually large orders, because a large over-order ties up money and creates waste.

## Assumptions
- Scope is the top 200 products in 10 stores
- Promotions are planned at least 14 days ahead
- Stock levels are recorded daily
- One developer full time
