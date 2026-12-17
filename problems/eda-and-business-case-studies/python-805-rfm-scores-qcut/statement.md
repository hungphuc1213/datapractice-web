# RFM Scores With qcut

> Topic: **Business Case Studies: EDA, Cohort & RFM** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Bloomly**, a (fictional) online flower shop in Vietnam selling bouquets and a monthly subscription box. `customers` holds accounts, `orders` the purchases and `events` the website tracking. CRM scores every customer with orders on Recency, Frequency and Monetary value.

This problem only uses the `orders` table.

## Data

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
def solve(orders):
    ...
```

## Requirements

- Reference date = the day after the latest `order_date` in the data.
- `recency_days` = days from the customer's last order to the reference date; `frequency` = number of orders; `monetary` = total amount (2 decimals).
- Scores 1-3 with `pd.qcut(x.rank(method='first'), 3, labels=[1, 2, 3])` after sorting customers by `customer_id`:
  `r_score` on **negative** recency (more recent = higher), `f_score` on frequency, `m_score` on monetary.
- `rfm` = the three scores as text, e.g. `'313'`.
- Return `customer_id`, `recency_days`, `frequency`, `monetary`, `r_score`, `f_score`, `m_score`, `rfm`, sorted by `customer_id`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `customer_id` | Customer |
| 2 | `recency_days` | Days since last order |
| 3 | `frequency` | Orders |
| 4 | `monetary` | Total spend |
| 5 | `r_score / f_score / m_score` | 1-3 (integers) |
| 6 | `rfm` | e.g. '313' |

**Sorting:** `customer_id` ascending. **Row order is checked.**

## Example output on the sample data (12/12 rows)

| customer_id | recency_days | frequency | monetary | r_score | f_score | m_score | rfm |
|---|---|---|---|---|---|---|---|
| 500 | 3 | 2 | 509 | 3 | 1 | 3 | 313 |
| 501 | 120 | 2 | 154 | 1 | 2 | 3 | 123 |
| 502 | 140 | 2 | 77.52 | 1 | 2 | 1 | 121 |
| 503 | 89 | 1 | 28.56 | 2 | 1 | 1 | 211 |
| 504 | 123 | 1 | 80.48 | 1 | 1 | 1 | 111 |
| 506 | 1 | 4 | 140.79 | 3 | 3 | 2 | 332 |
| 507 | 83 | 4 | 157.99 | 2 | 3 | 3 | 233 |
| 511 | 60 | 1 | 29 | 2 | 1 | 1 | 211 |
| 513 | 55 | 4 | 111.04 | 2 | 3 | 2 | 232 |
| 514 | 23 | 6 | 403.65 | 3 | 3 | 3 | 333 |
| 515 | 38 | 3 | 149.34 | 3 | 2 | 2 | 322 |
| 517 | 115 | 3 | 143.32 | 1 | 2 | 2 | 122 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
