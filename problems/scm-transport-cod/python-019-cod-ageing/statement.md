# Which COD Money Is Really Overdue?

> Topic: **Transport Cost and COD** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. Carriers must transfer the cash within 7 days of delivery. On 30 June 2026 a large amount is open. Most of it may simply not be due yet.

## Data

**`parcels`**

| Column | Type | Description |
|---|---|---|
| `parcel_id` | int | Parcel delivered |
| `carrier` | str | Carrier |
| `delivered_date` | datetime64 | Delivery day |
| `cod_amount` | int | Cash collected (VND) |

**`transfers`**

| Column | Type | Description |
|---|---|---|
| `transfer_id` | int | Transfer |
| `parcel_id` | int | Parcel; one parcel can be paid in two parts |
| `amount` | int | Amount received (VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(parcels, transfers):
    ...
```

## Requirements

- Open amount of a parcel = `cod_amount` − **all** its transfers.
- Due date = `delivered_date` + 7 days. On 30 June, days overdue = 30 June − due date. A parcel due **today** is not overdue.
- Split the open amount: `not_due` (≤ 0 days), `overdue_1_7`, `overdue_8_plus`. `overdue_pct` = overdue / open × 100, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `carrier` | Carrier |
| 2 | `open_amount` | Not transferred yet (VND) |
| 3 | `not_due` | Not due yet |
| 4 | `overdue_1_7` | 1 to 7 days overdue |
| 5 | `overdue_8_plus` | 8 days or more |
| 6 | `overdue_pct` | % overdue |

**Sorting:** `carrier` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| carrier | open_amount | not_due | overdue_1_7 | overdue_8_plus | overdue_pct |
|---|---|---|---|---|---|
| Fast Ship | 4930000 | 750000 | 1760000 | 2420000 | 84.79 |
| Green Go | 3595000 | 620000 | 670000 | 2305000 | 82.75 |
| Star Post | 5165000 | 1100000 | 960000 | 3105000 | 78.7 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
