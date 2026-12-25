# How Much Does the Window Decide?

> Topic: **Attribution and Incrementality** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. One tool uses a window of 7 days, another one 30 days. Before the teams argue about channels, show how the last-click result changes with the window alone.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `customer_id` | int | Customer (one order each) |
| `ordered_at` | datetime64 | Time of the order |

**`touches`**

| Column | Type | Description |
|---|---|---|
| `customer_id` | int | Customer |
| `channel` | str | Channel |
| `touched_at` | datetime64 | Contact, always before the order |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders, touches):
    ...
```

## Requirements

- For each window (7 and 30 days), an order belongs to the channel of its **last** contact that is at most that many days old.
- Orders without a contact in the window belong to `Direct`.
- Both columns add up to the number of orders. `change` = `orders_30d` − `orders_7d`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | Channel or Direct |
| 2 | `orders_7d` | Orders with 7 days |
| 3 | `orders_30d` | Orders with 30 days |
| 4 | `change` | Difference |

**Sorting:** `channel` A → Z. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| channel | orders_7d | orders_30d | change |
|---|---|---|---|
| Direct | 16 | 12 | -4 |
| E-mail | 13 | 14 | 1 |
| Search | 14 | 14 | 0 |
| Video | 0 | 3 | 3 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
