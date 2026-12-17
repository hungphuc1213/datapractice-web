# Acquisition Channel Quality

> Topic: **Business Case Studies: EDA, Cohort & RFM** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Bloomly**, a (fictional) online flower shop in Vietnam selling bouquets and a monthly subscription box. `customers` holds accounts, `orders` the purchases and `events` the website tracking. Marketing compares channels on conversion and value, not just signups.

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

- Per `acquisition_channel`: `signups` = customers, `buyers` = customers with at least one order, `conversion_pct` = buyers / signups * 100 (1 decimal),
  `revenue` = total amount of the channel's orders (2 decimals), `revenue_per_signup` = revenue / signups (2 decimals, from unrounded revenue).
- Every channel with signups appears. Return `acquisition_channel`, `signups`, `buyers`, `conversion_pct`, `revenue`, `revenue_per_signup`, sorted by `revenue_per_signup` from high to low.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `acquisition_channel` | Channel |
| 2 | `signups` | Customers |
| 3 | `buyers` | Customers with orders |
| 4 | `conversion_pct` | Buyers / signups % |
| 5 | `revenue` | Revenue |
| 6 | `revenue_per_signup` | Revenue per signup |

**Sorting:** `revenue_per_signup` descending. **Row order is checked.**

## Example output on the sample data (5/5 rows)

| acquisition_channel | signups | buyers | conversion_pct | revenue | revenue_per_signup |
|---|---|---|---|---|---|
| Facebook Ads | 4 | 3 | 75 | 941.65 | 235.41 |
| Organic | 6 | 5 | 83.3 | 592.38 | 98.73 |
| Google Ads | 5 | 3 | 60 | 370.18 | 74.04 |
| Referral | 2 | 1 | 50 | 80.48 | 40.24 |
| TikTok | 1 | 0 | 0 | 0 | 0 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
