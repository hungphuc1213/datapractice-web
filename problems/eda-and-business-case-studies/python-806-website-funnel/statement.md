# Website Conversion Funnel

> Topic: **Business Case Studies: EDA, Cohort & RFM** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Bloomly**, a (fictional) online flower shop in Vietnam selling bouquets and a monthly subscription box. `customers` holds accounts, `orders` the purchases and `events` the website tracking. Product wants the funnel view_product → add_to_cart → begin_checkout → purchase.

This problem only uses the `events` table.

## Data

**`events`**

| Column | Type | Description |
|---|---|---|
| `user_id` | int | Visitor = `customers.customer_id` |
| `event_name` | str | `'view_product'`, `'add_to_cart'`, `'begin_checkout'` or `'purchase'` |
| `event_time` | datetime64 | Event time (a user can repeat an event) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(events):
    ...
```

## Requirements

- `users` = **distinct** users who fired each event (repeats count once; a user is counted at a step even if tracking missed an earlier step).
- `pct_of_first` = users / users at `view_product` * 100; `pct_of_prev` = users / users at the previous step * 100 (missing for the first step). Both 1 decimal.
- Return `step` (the event name), `users`, `pct_of_first`, `pct_of_prev`, in funnel order.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `step` | Event name |
| 2 | `users` | Distinct users |
| 3 | `pct_of_first` | % of the first step |
| 4 | `pct_of_prev` | % of the previous step |

**Sorting:** Funnel order. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| step | users | pct_of_first | pct_of_prev |
|---|---|---|---|
| view_product | 18 | 100 | NaN |
| add_to_cart | 14 | 77.8 | 77.8 |
| begin_checkout | 13 | 72.2 | 92.9 |
| purchase | 12 | 66.7 | 92.3 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
