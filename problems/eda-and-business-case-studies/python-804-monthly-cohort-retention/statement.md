# Monthly Cohort Retention Matrix

> Topic: **Business Case Studies: EDA, Cohort & RFM** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Bloomly**, a (fictional) online flower shop in Vietnam selling bouquets and a monthly subscription box. `customers` holds accounts, `orders` the purchases and `events` the website tracking. Growth wants a cohort table: customers grouped by the month of their **first order**, and the share still ordering in later months.

This problem only uses the tables `orders`, `customers`.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order ID (unique) |
| `customer_id` | int | Customer (`customers.customer_id`) |
| `order_date` | datetime64 | Order date |
| `amount_usd` | float | Order amount (USD) |
| `is_subscription` | bool | `True` for a monthly flower subscription box |

**`customers`**

| Column | Type | Description |
|---|---|---|
| `customer_id` | int | Customer ID (unique) |
| `signup_date` | datetime64 | Account creation date |
| `acquisition_channel` | str | `'Organic'`, `'Facebook Ads'`, `'TikTok'`, `'Referral'` or `'Google Ads'` |
| `city` | str | City |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders, customers):
    ...
```

## Requirements

- `cohort` = month of the customer's first order (`'YYYY-MM'`); `month_index` = number of months between the cohort month and the order month (0 for the first month).
- Active customers per cohort and month_index = **distinct** customers with at least one order.
- `retention` = active / active at month_index 0, in percent rounded to **1 decimal**.
- Return a wide table: `cohort`, then columns `m0`, `m1`, … up to the largest index in the data; missing combinations → **0.0**. Sorted by `cohort`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `cohort` | First-order month |
| 2 | `m0, m1, …` | Retention % in month k after the first order |

**Sorting:** `cohort` ascending. **Row order is checked.**

## Example output on the sample data (5/5 rows)

| cohort | m0 | m1 | m2 | m3 | m4 | m5 |
|---|---|---|---|---|---|---|
| 2026-02 | 100 | 100 | 75 | 25 | 25 | 25 |
| 2026-03 | 100 | 33.3 | 0 | 33.3 | 0 | 0 |
| 2026-04 | 100 | 0 | 0 | 0 | 0 | 0 |
| 2026-05 | 100 | 66.7 | 33.3 | 0 | 0 | 0 |
| 2026-06 | 100 | 100 | 0 | 0 | 0 | 0 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
