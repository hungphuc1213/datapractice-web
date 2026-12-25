# Position-Based Attribution (40/20/40)

> Topic: **Attribution and Incrementality** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. Last click ignores the start of a journey, linear overrates the middle. The team agrees on a compromise: 40% for the first contact, 40% for the last, 20% for everything between.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order |
| `amount` | int | Order value (VND) |

**`touches`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order it belongs to (already matched) |
| `channel` | str | Channel |
| `touched_at` | datetime64 | Time (rows are not sorted) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders, touches):
    ...
```

## Requirements

- 3 contacts or more: first 40%, last 40%, the other 20% shared equally between the middle ones.
- 2 contacts: 50% each. 1 contact: 100%.
- `revenue` with 0 decimals; `share_pct` = share of the total revenue, 2 decimals, from the unrounded values.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | Channel |
| 2 | `touches` | Contacts |
| 3 | `revenue` | Revenue credited |
| 4 | `share_pct` | Share of revenue |

**Sorting:** `channel` A → Z. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| channel | touches | revenue | share_pct |
|---|---|---|---|
| E-mail | 12 | 872800 | 10.38 |
| Search | 11 | 1290400 | 15.34 |
| Social | 16 | 2932000 | 34.85 |
| Video | 13 | 3316800 | 39.43 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
