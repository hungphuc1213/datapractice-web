# Fix an Unbalanced Sample with a Stratified Estimate

> Topic: **Sampling & Estimation** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **FoodNow** (fictional). The survey reached far more people in some cities than their share of customers, so the plain average is biased. Reweight each city's mean by its real share.

## Data

**`responses`**

| Column | Type | Description |
|---|---|---|
| `response_id` | int | Response |
| `city` | str | City |
| `spend_k` | int | Monthly spend (thousand VND) |

**`city_share`**

| Column | Type | Description |
|---|---|---|
| `city` | str | City |
| `population_share` | float | Share of all customers (sums to 1) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(responses, city_share):
    ...
```

## Requirements

- `simple_mean` = mean of every response.
- `stratified_mean` = Σ (city mean × population_share).
- `difference` = simple_mean − stratified_mean.
- Return **one row**, **2 decimals**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `simple_mean` | Plain sample mean |
| 2 | `stratified_mean` | Mean reweighted by city share |
| 3 | `difference` | Bias of the plain mean |

**Sorting:** Single row. Row order is not checked.

## Example output on the sample data (1/1 rows)

| simple_mean | stratified_mean | difference |
|---|---|---|
| 213.56 | 236.83 | -23.27 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
