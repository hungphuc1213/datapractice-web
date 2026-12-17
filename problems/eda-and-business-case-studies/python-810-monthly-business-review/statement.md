# Monthly Business Review (MBR) Table

> Topic: **Business Case Studies: EDA, Cohort & RFM** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Bloomly**, a (fictional) online flower shop in Vietnam selling bouquets and a monthly subscription box. `customers` holds accounts, `orders` the purchases and `events` the website tracking. The CEO's monthly review needs one row per order month with growth and customer-mix KPIs.

This problem only uses the tables `customers`, `orders`.

## Data

**`customers`**

| Column | Type | Description |
|---|---|---|
| `customer_id` | int | Customer ID (unique) |
| `signup_date` | datetime64 | Account creation date |
| `acquisition_channel` | str | `'Organic'`, `'Facebook Ads'`, `'TikTok'`, `'Referral'` or `'Google Ads'` |
| `city` | str | City |

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order ID (unique) |
| `customer_id` | int | Customer (`customers.customer_id`) |
| `order_date` | datetime64 | Order date |
| `amount_usd` | float | Order amount (USD) |
| `is_subscription` | bool | `True` for a monthly flower subscription box |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(customers, orders):
    ...
```

## Requirements

- `month` = order month `'YYYY-MM'`.
- `revenue` (2 decimals), `orders`, `customers` (distinct), `aov` = revenue / orders (2 decimals).
- `new_customers` = customers whose **first ever order** is in that month; `returning_customers` = `customers - new_customers`.
- `revenue_growth_pct` = month-over-month change of revenue in % (1 decimal, missing for the first month).
- Return `month`, `revenue`, `orders`, `customers`, `new_customers`, `returning_customers`, `aov`, `revenue_growth_pct`, sorted by `month`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | 'YYYY-MM' |
| 2 | `revenue` | Revenue |
| 3 | `orders` | Orders |
| 4 | `customers` | Distinct buyers |
| 5 | `new_customers` | First-time buyers |
| 6 | `returning_customers` | Repeat buyers |
| 7 | `aov` | Average order value |
| 8 | `revenue_growth_pct` | MoM revenue change % |

**Sorting:** `month` ascending. **Row order is checked.**

## Example output on the sample data (6/6 rows)

| month | revenue | orders | customers | new_customers | returning_customers | aov | revenue_growth_pct |
|---|---|---|---|---|---|---|---|
| 2026-02 | 170.99 | 4 | 4 | 4 | 0 | 42.75 | NaN |
| 2026-03 | 462.78 | 8 | 7 | 3 | 4 | 57.85 | 170.6 |
| 2026-04 | 262.77 | 6 | 5 | 1 | 4 | 43.8 | -43.2 |
| 2026-05 | 149.96 | 4 | 4 | 3 | 1 | 37.49 | -42.9 |
| 2026-06 | 813.67 | 7 | 5 | 1 | 4 | 116.24 | 442.6 |
| 2026-07 | 124.52 | 4 | 3 | 0 | 3 | 31.13 | -84.7 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
