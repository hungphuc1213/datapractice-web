# Master GroupBy & Aggregation

`groupby` is pandas' `GROUP BY`, built on the idea **split → apply → combine**: split rows into groups, apply a function to each group, combine the results. Knowing *which* apply step you need (aggregate, transform or filter) is what this topic is about.

Example `orders`:

| order_id | seller | category | amount | voucher | status | month |
|---|---|---|---|---|---|---|
| 1 | S1 | phone | 500 | V10 | delivered | 2026-01 |
| 2 | S1 | case | 20 | NaN | delivered | 2026-01 |
| 3 | S1 | phone | 450 | NaN | returned | 2026-02 |
| 4 | S2 | case | 25 | V10 | delivered | 2026-01 |
| 5 | S2 | case | 30 | NaN | delivered | 2026-02 |

## 1. Aggregate: one row per group

![groupby: split, apply, combine](/lessons/groupby-split-apply-combine/split-apply-combine.svg)

```python
df.groupby("category")["amount"].sum()                        # Series indexed by category
df.groupby("category", as_index=False)["amount"].sum()        # DataFrame with a category column
df.groupby(["seller", "category"], as_index=False)["amount"].sum()
```

`as_index=False` (or `.reset_index()`) gives you normal columns, which is what the checker expects.

## 2. Named aggregation: many metrics, clean names

```python
scorecard = df.groupby("seller", as_index=False).agg(
    orders=("order_id", "count"),
    revenue=("amount", "sum"),
    avg_order=("amount", "mean"),
    categories=("category", "nunique"),
    first_month=("month", "min"),
)
```

The pattern is `new_name=(column, function)`. No MultiIndex columns, no renaming afterwards.

## 3. count vs size

```python
df.groupby("seller")["voucher"].count()   # non-null vouchers per seller: S1 1, S2 1
df.groupby("seller").size()               # rows per seller:              S1 3, S2 2
```

`count` skips NaN, `size` counts every row (like `COUNT(col)` vs `COUNT(*)`).

## 4. Shares inside a group

"Share of each status in a seller's orders":

```python
counts = df.groupby(["seller", "status"]).size().reset_index(name="n")
counts["share"] = counts["n"] / counts.groupby("seller")["n"].transform("sum")
```

Or directly: `df.groupby("seller")["status"].value_counts(normalize=True)`.

## 5. transform: a group value on every row

`transform` returns a result **with the same index as the input**, so you can put it back as a column:

![agg vs transform](/lessons/groupby-split-apply-combine/agg-vs-transform.svg)

```python
df["seller_total"] = df.groupby("seller")["amount"].transform("sum")
df["share_of_seller"] = df["amount"] / df["seller_total"]
df["cat_avg"] = df.groupby("category")["amount"].transform("mean")
above = df[df["amount"] > df["cat_avg"]]          # orders above their category average
```

This replaces "aggregate then merge back" in one line. SQL equivalent: `SUM(amount) OVER (PARTITION BY seller)`.

Other useful transforms: `"rank"`, `"cumsum"`, `"count"`, `lambda s: s - s.mean()`.

## 6. filter: keep or drop whole groups

```python
active = df.groupby("seller").filter(lambda g: len(g) >= 3)    # sellers with ≥ 3 orders, all their rows
```

The function receives each group's DataFrame and returns True/False. Like SQL `HAVING`, but you keep the original rows. A vectorized alternative is often faster:

```python
active = df[df.groupby("seller")["order_id"].transform("count") >= 3]
```

## 7. Best row per group: idxmax / sort + head

"Top category by revenue for each seller":

```python
rev = df.groupby(["seller", "category"], as_index=False)["amount"].sum()
top = rev.loc[rev.groupby("seller")["amount"].idxmax()]        # one row per seller
```

`idxmax` returns the index label of the first maximum, so ties keep the first row in the current order. To control ties, sort first and use `head`:

```python
top = (rev.sort_values(["seller", "amount", "category"], ascending=[True, False, True])
          .groupby("seller").head(1))
```

`groupby(...).head(n)` = top-n per group after sorting.

## 8. Multiple keys and pivoting results

```python
by_cat_month = df.groupby(["category", "month"])["amount"].sum().unstack(fill_value=0)
```

`unstack` moves the last index level (month) into columns, a quick pivot table. `fill_value=0` fills combinations with no orders.

When the data has a date instead of a month column, build the month key first (dates are covered in depth in topic 7):

```python
df["month"] = df["order_date"].dt.strftime("%Y-%m")   # 2026-01-15 -> "2026-01"
```

## 9. NaN keys and categories

- Rows whose group key is NaN are **dropped** by default. Use `groupby(col, dropna=False)` to keep them as their own group.
- Grouping by a Categorical column may produce rows for unused categories; pass `observed=True` to avoid them.

## 10. Putting it together: a tier report

```python
def solve(orders, sellers):
    df = orders.merge(sellers[["seller", "tier"]], on="seller", how="left")
    report = df.groupby("tier", as_index=False).agg(
        sellers=("seller", "nunique"),
        orders=("order_id", "count"),
        revenue=("amount", "sum"),
        return_rate=("status", lambda s: (s == "returned").mean()),
    )
    report["return_rate"] = report["return_rate"].round(3)
    return report.sort_values("revenue", ascending=False, ignore_index=True)
```

## Checklist

- Need one row per group (agg), one value per original row (transform) or whole groups kept/dropped (filter)?
- `as_index=False` / `reset_index()` so keys are columns?
- `count` (non-null) vs `size` (rows) vs `nunique` (distinct)?
- Ties in idxmax / head handled with an explicit sort?
- NaN keys: dropped by default, `dropna=False` if they must stay.
