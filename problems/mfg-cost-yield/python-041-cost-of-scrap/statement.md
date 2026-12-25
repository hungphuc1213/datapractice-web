# The Later the Scrap, the Higher the Cost

> Topic: **Cost, BOM and Yield** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory. Cutting has the most scrap. Does it also cost the most? A frame that is thrown away after painting has already used material and work of every earlier station.

## Data

**`stations`**

| Column | Type | Description |
|---|---|---|
| `station` | str | Station |
| `step_no` | int | Order (rows are not sorted) |
| `material_cost` | int | Material added per frame (VND) |
| `work_cost` | int | Work added per frame (VND) |

**`scrapped`**

| Column | Type | Description |
|---|---|---|
| `frame_id` | int | Scrapped frame |
| `station` | str | Station after which it was thrown away |
| `reason` | str | Reason |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(stations, scrapped):
    ...
```

## Requirements

- `cost_per_frame` = material + work of this station **and all earlier ones**.
- `scrap_cost` = frames × `cost_per_frame`.
- `cost_share_pct` = share of the total scrap cost, 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `station` | Station |
| 2 | `frames` | Frames scrapped |
| 3 | `cost_per_frame` | Money already spent per frame |
| 4 | `scrap_cost` | Cost of the scrap |
| 5 | `cost_share_pct` | Share of the cost |

**Sorting:** order of the stations. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| station | frames | cost_per_frame | scrap_cost | cost_share_pct |
|---|---|---|---|---|
| Cut | 46 | 300000 | 13800000 | 33.9 |
| Weld | 24 | 415000 | 9960000 | 24.4 |
| Paint | 19 | 551000 | 10469000 | 25.7 |
| Assembly | 6 | 1089000 | 6534000 | 16 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
