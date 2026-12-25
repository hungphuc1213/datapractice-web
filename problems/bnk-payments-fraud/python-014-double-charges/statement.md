# Finding Double Charges

> Topic: **Payments and Fraud** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. Customers complain that they were charged twice for one purchase. A slow terminal sends the same payment again a few minutes later. Find these payments before the next complaint.

## Data

**`payments`**

| Column | Type | Description |
|---|---|---|
| `payment_id` | int | Payment (not in time order) |
| `card_id` | int | Card |
| `merchant` | str | Merchant |
| `amount` | int | Amount (VND) |
| `minute` | int | Minutes since the start of the month |
| `status` | str | 'success' or 'failed' |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(payments):
    ...
```

## Requirements

- Use successful payments only: a failed payment followed by a success is a normal retry.
- A payment is a double charge when the **previous successful** payment with the same card, merchant **and** amount was at most **5 minutes** earlier (5 included). Only the later one is counted.
- One row per merchant with a successful payment, 0 when it has no double charge. `double_rate_pct` = double charges / successful payments × 100, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `merchant` | Merchant |
| 2 | `successful_payments` | Successful payments |
| 3 | `double_charges` | Double charges |
| 4 | `amount_to_refund` | Amount to refund (VND) |
| 5 | `double_rate_pct` | Rate (%) |

**Sorting:** `merchant` A → Z. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| merchant | successful_payments | double_charges | amount_to_refund | double_rate_pct |
|---|---|---|---|---|
| Cafe | 13 | 1 | 570000 | 7.69 |
| Cinema | 21 | 6 | 1180000 | 28.57 |
| Fuel | 27 | 9 | 2920000 | 33.33 |
| Market | 7 | 2 | 430000 | 28.57 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
