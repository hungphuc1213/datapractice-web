# Cups per Day: Mean, Median and Mode

> Topic: **Central Tendency** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **BeanBox**, a (fictional) chain of coffee kiosks in Ho Chi Minh City. `daily_sales` has one row per kiosk per day. Before planning stock, the operations team wants the three measures of a typical day for each kiosk.

## Data

**`daily_sales`**

| Column | Type | Description |
|---|---|---|
| `day` | datetime64 | Sales day |
| `store` | str | Kiosk name |
| `cups` | int | Cups sold that day |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(daily_sales):
    ...
```

## Requirements

- One row per `store`.
- `mean_cups` = average cups per day, rounded to **2 decimals**.
- `median_cups` = median of the daily cups (with an even number of days it is the average of the two middle values).
- `mode_cups` = the most frequent daily value; when several values tie, keep the **smallest**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store` | Kiosk |
| 2 | `mean_cups` | Mean cups per day, 2 decimals |
| 3 | `median_cups` | Median cups per day |
| 4 | `mode_cups` | Most frequent value (smallest on ties) |

**Sorting:** `store` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| store | mean_cups | median_cups | mode_cups |
|---|---|---|---|
| Ben Thanh | 22.75 | 22 | 22 |
| Phu My Hung | 35 | 36 | 36 |
| Thao Dien | 27.62 | 27 | 26 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
