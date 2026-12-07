# KPIs by Business Model

The right KPIs depend on **how the company makes money**. An e-commerce site lives on traffic, conversion and basket size; a subscription app lives on keeping customers month after month; a payment wallet lives on transaction volume and reliability. This topic gives you the core KPI set of four common models, the formulas behind them, and the SQL habits that keep the numbers correct. The exercises compute each KPI from raw tables.

## 1. E-commerce

| KPI | Formula | Notes |
|---|---|---|
| GMV (Gross Merchandise Value) | Sum of order values | Decide whether cancelled / returned orders count; usually completed orders only |
| Net revenue | GMV − discounts − returns − (for marketplaces) seller payouts | What the company actually keeps |
| Orders | Number of completed orders | |
| AOV (Average Order Value) | GMV / orders | Ratio of sums, not average of daily AOVs |
| Conversion rate | Orders / sessions, or buyers / visitors | State which one (topic 5) |
| Repeat purchase rate | Customers with ≥ 2 orders in the period / customers with ≥ 1 order | Loyalty signal |

![E-commerce revenue as a metric tree](/lessons/kpi-business-models/ecommerce-tree.svg)

The core identity: **Revenue = Sessions × Conversion rate × AOV**. Every change in revenue comes from one of these three levers, and each lever belongs to a different team (marketing, product/UX, merchandising/pricing).

**Worked example.** 200,000 sessions × 2.5% conversion × 350,000 VND AOV = 5,000 orders × 350,000 = **1.75B VND**.

## 2. E-wallet / payments

| KPI | Formula / meaning |
|---|---|
| TPV (Total Payment Volume) | Sum of successful payment amounts |
| Transacting users (MAU) | Users with ≥ 1 successful payment in the month |
| Transactions per user | Successful payments / transacting users (frequency) |
| Take rate | Revenue from fees / TPV |
| Payment success rate | Successful payment requests / all payment requests |
| Revenue | TPV × take rate |

A wallet can grow TPV with a few large transfers while active users fall, so TPV is always read together with transacting users and frequency.

## 3. Subscription (SaaS, streaming, learning apps)

| KPI | Formula |
|---|---|
| MRR (Monthly Recurring Revenue) | Sum of the monthly price of all active subscriptions (annual plans ÷ 12) |
| Customer churn rate | Subscriptions cancelled during the month / subscriptions active at the start of the month |
| Revenue churn | MRR lost from cancellations and downgrades / MRR at the start |
| ARPU (Average Revenue Per User) | MRR / active subscriptions |
| LTV (Lifetime Value), predictive | ARPU × gross margin / monthly churn rate |
| LTV, historical | Revenue from a group of customers so far / customers in the group (customers with no purchase count as 0) |
| CAC (Customer Acquisition Cost) | Sales and marketing spend / new paying customers |
| Payback period | CAC / (ARPU × gross margin), in months |

**MRR movement** explains the change month to month:

> MRR(end) = MRR(start) + new MRR + expansion MRR − contraction MRR − churned MRR

**Worked example.** ARPU = 120,000 VND, gross margin 80%, monthly churn 4% → LTV = 120,000 × 0.8 / 0.04 = **2.4M VND**. With CAC = 600,000 VND, **LTV / CAC = 4**, and payback = 600,000 / 96,000 ≈ **6.3 months**.

The **historical** LTV is simpler and is what you compute when the data is short or churn is unstable: exercise sql-845 uses it per acquisition channel.

Rules of thumb used by many investors: **LTV / CAC ≥ 3** and **payback ≤ 12 months**. Below 1, every new customer loses money.

Note the denominator of churn: **active at the start of the period**. Customers who joined and cancelled within the same month should be handled by an explicit rule, otherwise they inflate or hide churn.

## 4. Marketing / performance ads

| KPI | Formula |
|---|---|
| CTR (Click-through rate) | Clicks / impressions |
| CPC (Cost per click) | Spend / clicks |
| CVR (Conversion rate) | Conversions / clicks |
| CPA (Cost per acquisition) | Spend / conversions |
| ROAS (Return on ad spend) | Revenue attributed to ads / spend |

They link together: **CPA = CPC / CVR**, and **ROAS = revenue per conversion / CPA**. A channel with a low CTR is not necessarily bad: what matters is CPA and ROAS compared with the margin.

Attribution matters: the same order can be claimed by Facebook, Google and email. State the attribution model (last click, first click, data-driven) next to every ROAS.

## 5. Marketplace / two-sided platforms

Marketplaces (ride hailing, food delivery, e-commerce platforms) need KPIs for **both sides**:

- Demand: active buyers, orders per buyer, conversion.
- Supply: active sellers / drivers, listings, acceptance rate.
- Matching: fill rate (requests that get served), time to match, cancellation rate.
- Economics: GMV, take rate, incentives as % of GMV.

## 6. SQL habits for business KPIs

**Ratios of sums, not averages of ratios.** A rate for a group is `SUM(numerator) / SUM(denominator)`. Averaging daily rates gives a quiet day the same weight as a busy one.

```sql
-- CTR by channel: ratio of sums
SELECT channel,
       SUM(clicks) * 100.0 / NULLIF(SUM(impressions), 0) AS ctr_pct
FROM ad_daily
GROUP BY channel;
```

**Keep empty days and empty groups.** Days without orders must still appear (generate the calendar and `LEFT JOIN`), otherwise daily averages are too optimistic. Customers without purchases still count in "revenue per customer".

**Protect divisions.** `NULLIF(denominator, 0)` returns NULL for an empty segment instead of an error or a fake zero.

**Fix the grain before joining.** Joining orders to order items before summing order value multiplies GMV by the number of items. Aggregate each table to the same grain first.

## 7. Common mistakes

- Comparing GMV across months that count cancelled orders differently.
- Computing AOV as the average of daily AOVs.
- Using total customers instead of customers active at the start as the churn denominator.
- Reading ROAS without the attribution model or margin.
- Looking only at TPV in a wallet and missing a drop in active users.

## Key takeaways

- E-commerce: GMV, net revenue, AOV, conversion; Revenue = Sessions × CR × AOV.
- Payments: TPV, transacting users, frequency, take rate, success rate.
- Subscription: MRR (and its movement), churn, ARPU, LTV, CAC, payback; LTV / CAC ≥ 3.
- Marketing: CTR, CPC, CVR, CPA, ROAS, always with the attribution model.
- In SQL: ratios of sums, keep empty days and groups, NULLIF for divisions, aggregate to one grain before joining.
