# Probability That a Customer Buys Again

> Topic: **Probability Basics** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

**PetPal** (fictional) wants a simple estimate: if we pick one customer at random, what is the probability that they ordered more than once this quarter?

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order ID |
| `customer_id` | int | Customer ID |
| `order_date` | datetime64 | Order date |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders):
    ...
```

## Requirements

- `customers` = number of distinct customers.
- `repeat_customers` = customers with **2 or more** orders.
- `repeat_rate` = repeat_customers / customers, rounded to **4 decimals**. Return one row.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `customers` | Distinct customers |
| 2 | `repeat_customers` | Customers with 2+ orders |
| 3 | `repeat_rate` | Probability of a repeat customer, 4 decimals |

**Sorting:** one row. **Row order is checked.**

## Example output on the sample data (1/1 rows)

| customers | repeat_customers | repeat_rate |
|---|---|---|
| 20 | 9 | 0.45 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
