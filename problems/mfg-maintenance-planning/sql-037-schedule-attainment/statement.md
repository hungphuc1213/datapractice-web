# Was the Production Plan Really Followed?

> Course: **Manufacturing & Quality Analytics** · Topic: **Maintenance & Planning** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. The factory reports 100% of the planned quantity. Customers still wait for their models. Measure the plan model by model.

## Data

**`plan`**

| Column | Type | Description |
|---|---|---|
| `week_no` | INTEGER | week |
| `model` | TEXT | model |
| `quantity` | INTEGER | planned units |

**`produced`**

| Column | Type | Description |
|---|---|---|
| `batch_id` | INTEGER | batch |
| `week_no` | INTEGER | week |
| `model` | TEXT | model; sometimes one that was not planned |
| `quantity` | INTEGER | units made |

## Requirements

- Add up the batches per week and model first.
- `produced_of_plan` = units made of the **planned** models. Unplanned models are left out.
- `attainment_pct` = Σ of the smaller value of made and planned per model / Σ planned × 100, 1 decimal.
- `models_short` = planned models with fewer units than planned (also those not made at all).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `week_no` | week |
| 2 | `planned` | planned units |
| 3 | `produced_of_plan` | units made of planned models |
| 4 | `attainment_pct` | schedule attainment |
| 5 | `models_short` | models short |

**Sorting:** By `week_no`.

## Example output on the sample data (4/4 rows)

| week_no | planned | produced_of_plan | attainment_pct | models_short |
|---|---|---|---|---|
| 1 | 540 | 474 | 74.8 | 2 |
| 2 | 360 | 294 | 81.7 | 1 |
| 3 | 490 | 200 | 40.8 | 3 |
| 4 | 470 | 352 | 68.1 | 1 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
