# SLA in Working Days

> Topic: **From Order to Delivery** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. The contract counts **working days**: Monday to Friday, without public holidays. Around 30 April and 1 May, counting calendar days would punish the drivers for a holiday.

## Data

**`shipments`**

| Column | Type | Description |
|---|---|---|
| `shipment_id` | int | Shipment |
| `service` | str | Service |
| `pickup_date` | datetime64 | Pickup, always a working day |
| `delivered_date` | datetime64 | Delivery, always a working day |

**`holidays`**

| Column | Type | Description |
|---|---|---|
| `holiday` | datetime64 | Public holiday |

**`sla`**

| Column | Type | Description |
|---|---|---|
| `service` | str | Service |
| `max_days` | int | Working days allowed |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(shipments, holidays, sla):
    ...
```

## Requirements

- Working days used = working days **after** the pickup, up to the delivery day. Pickup Friday and delivery Monday = 1; same day = 0.
- On time when the days used are **at most** `max_days`.
- `avg_working_days` and `sla_pct` (on time / shipments × 100): 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `service` | Service |
| 2 | `shipments` | Shipments |
| 3 | `avg_working_days` | Average working days |
| 4 | `on_time` | On time |
| 5 | `sla_pct` | SLA (%) |

**Sorting:** `service` A → Z. **Row order is checked.**

## Example output on the sample data (2/2 rows)

| service | shipments | avg_working_days | on_time | sla_pct |
|---|---|---|---|---|
| Express | 28 | 0.89 | 21 | 75 |
| Standard | 19 | 2.53 | 12 | 63.16 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
