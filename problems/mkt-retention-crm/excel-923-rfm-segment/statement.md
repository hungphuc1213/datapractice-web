# RFM Segment per Customer

> Topic: **Retention and CRM** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. The CRM team will send four different messages on Monday. Sort eight test customers into segments before the rule goes live.

## Data

**Sheet `customers`** — 8 customers in rows 2-9

| Column | Name | Type | Description |
|---|---|---|---|
| A | `customer_id` | text | Customer |
| B | `last_order` | date | Date of the last order |
| C | `orders` | number (integer) | Orders in the period |
| D | `spent` | number (integer) | Money spent (thousand VND) |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `report_date` | date | Report date |
| B | `active_days` | number (integer) | Active up to this many days |
| C | `loyal_orders` | number (integer) | Loyal from this many orders |

## Answer sheet

Fill the highlighted cells **A2:D9** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `customers`; `customer_id` is a reference to `customers!A2`, `customers!A3`…

## Requirements

- A customer is active when `recency_days` is **at most** `active_days`.
- A customer is loyal **from** `loyal_orders` orders. Active and loyal → `Champion`, active only → `Active`.
- Silent but loyal → `At risk`. Silent and not loyal → `Lost`.

## Output

Answer table (range A1:D9), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `customer_id` | Customer |
| 2 | `recency_days` | days from the last order to the report date |
| 3 | `avg_order` | spent ÷ orders, 1 decimal |
| 4 | `segment` | Champion, Active, At risk or Lost |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (8/8 rows)

| customer_id | recency_days | avg_order | segment |
|---|---|---|---|
| C101 | 5 | 257 | Champion |
| C102 | 20 | 873.6 | Champion |
| C103 | 60 | 546 | Champion |
| C104 | 90 | 285 | Active |
| C105 | 130 | 799.9 | At risk |
| C106 | 30 | 338 | Active |
| C107 | 200 | 216 | At risk |
| C108 | 91 | 162 | At risk |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `IF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
