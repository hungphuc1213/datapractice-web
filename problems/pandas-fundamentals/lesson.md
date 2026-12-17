# pandas Basics: Select, Filter & Sort

pandas is the Python library analysts use for tables. A **DataFrame** is a table (rows × named columns); a **Series** is one column. In every problem of this course you write a function `solve(...)` that receives one DataFrame per input table and **returns a DataFrame**. The checker compares your returned columns and values with the expected result.

```python
import pandas as pd

def solve(menu_items):
    result = menu_items[["name", "price"]]
    return result
```

Example `menu_items`:

| item_id | name | category | size | price | calories | is_decaf |
|---|---|---|---|---|---|---|
| 1 | Espresso | coffee | S | 35000 | 5 | False |
| 2 | Caffe Latte | coffee | L | 55000 | 190 | False |
| 3 | Green Tea | tea | L | 40000 | NaN | False |
| 4 | Decaf Latte | coffee | M | 52000 | 150 | True |
| 5 | Cold Brew | coffee | L | 50000 | 10 | False |

## 1. Look at the data

![Anatomy of a DataFrame: index, columns, rows and a Series](/lessons/pandas-fundamentals/df-anatomy.svg)

```python
df.head()          # first 5 rows
df.shape           # (5, 7)
df.dtypes          # type of each column
df.info()          # types + non-null counts
df.describe()      # count, mean, min, quartiles, max of numeric columns
df["category"].value_counts()   # coffee 4, tea 1
```

## 2. Selecting columns

```python
df["price"]                     # a Series
df[["name", "price"]]           # a DataFrame (note the double brackets)
df.rename(columns={"name": "item_name"})
```

The column **order** of your result is the order of the list you pass. Name columns exactly as the statement asks.

## 3. Filtering rows with boolean masks

A comparison on a column produces a Series of True/False; passing it inside `[]` keeps the True rows.

![Filtering rows with a boolean mask](/lessons/pandas-fundamentals/boolean-mask.svg)

```python
df[df["price"] <= 50000]
df[(df["category"] == "tea") | (df["size"] == "L")]
df[(df["category"] == "coffee") & ~df["is_decaf"]]
```

- Use `&` (and), `|` (or), `~` (not), **not** the Python words `and`/`or`/`not`.
- Wrap every condition in parentheses: `&` binds tighter than `==`.
- `df["category"].isin(["tea", "cold brew"])` = SQL `IN`.
- `df["price"].between(40000, 55000)` is inclusive on both ends by default.

## 4. loc and iloc

![loc selects by label, iloc by position](/lessons/pandas-fundamentals/loc-iloc.svg)

```python
df.loc[df["price"] > 50000, ["name", "price"]]   # rows by condition/label, columns by name
df.iloc[0:3, 0:2]                                 # rows/columns by position (end excluded)
```

`loc` is label-based (and the end of a slice is **included**); `iloc` is position-based (end excluded). Prefer `loc` to filter and select in one step; it also avoids the "SettingWithCopy" warning when you assign:

```python
df.loc[df["size"] == "L", "price"] = df["price"] * 1.1
```

## 5. Missing values: NaN

```python
df["calories"].isna()            # True where missing
df[df["calories"].isna()]        # Green Tea
df["calories"].notna()
df["calories"].fillna(0)
df.dropna(subset=["calories"])
```

`NaN == NaN` is False, so never test `df["calories"] == None`. Aggregations (`mean`, `sum`) skip NaN by default, like SQL.

## 6. Text filters with .str

```python
df[df["name"].str.contains("Latte", case=False)]
df[df["name"].str.startswith("Caffe")]
df["name"].str.lower()
```

`str.contains` treats the pattern as a regular expression by default; pass `regex=False` for plain text with special characters. If the column has NaN, add `na=False`.

## 7. New columns (vectorized)

Operations on whole columns are fast and need no loop:

```python
df["price_with_tax"] = (df["price"] * 1.08).round(0)
df["price_per_100kcal"] = df["price"] / df["calories"] * 100
```

Division by 0 gives `inf`; division by NaN gives NaN. If the statement wants NaN instead of inf: `.replace([np.inf, -np.inf], np.nan)`.

`df.assign(...)` returns a new DataFrame, handy for chaining:

```python
result = df.assign(price_k=lambda d: d["price"] / 1000)[["name", "price_k"]]
```

## 8. Sorting and top-N

```python
df.sort_values("price", ascending=False)
df.sort_values(["category", "price"], ascending=[True, False])
df.nlargest(3, "price", keep="all")    # top 3, keeping ties on the 3rd value
```

`keep="all"` may return more than 3 rows when there are ties; `keep="first"` returns exactly 3. Read the statement.

After filtering/sorting, `reset_index(drop=True)` gives a clean 0..n-1 index.

## 9. Dates

```python
df["ordered_at"] = pd.to_datetime(df["ordered_at"])
df[(df["ordered_at"] >= "2026-02-01") & (df["ordered_at"] < "2026-02-08")]
df["ordered_at"].dt.day_name()
```

Convert text to datetime **before** comparing, otherwise you compare strings.

## Checklist

- Returned a DataFrame with exactly the requested columns, in order?
- Conditions combined with `&`/`|` and each one in parentheses?
- NaN tested with `isna()` / `notna()`?
- Sorting direction and tie rule (`keep=`) as the statement says?
- `reset_index(drop=True)` if the index should not carry over?
