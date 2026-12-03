# Column Calculations & Conditional Logic

Most analysis columns are formulas or business rules: load factor = passengers / seats, "on time if delay ≤ 15 minutes", "fare tier by price band". pandas gives you several tools; picking the right one keeps code short, correct and fast.

Example `flights`:

| flight_no | aircraft | seats | passengers | distance_km | delay_min | fare |
|---|---|---|---|---|---|---|
| VN101 | A321neo | 200 | 180 | 1150 | 0 | 1.6M |
| VN205 | A350-900 | 305 | 250 | 1700 | 25 | 2.1M |
| VJ311 | A320 | 180 | 90 | 600 | 70 | 0.9M |
| QH402 | B787-9 | 294 | 294 | 2300 | NaN | 2.8M |

## 1. Vectorized arithmetic first

```python
df["load_factor"] = (df["passengers"] / df["seats"]).round(3)
df["revenue_per_seat_km"] = df["fare"] * df["passengers"] / (df["seats"] * df["distance_km"])
```

Element-wise, no loop, NaN propagates. This should be your default.

## 2. Two outcomes: np.where

![np.where turns a condition into one of two values](/lessons/vectorized-ops-apply-map/np-where.svg)

```python
import numpy as np
df["status"] = np.where(df["delay_min"] <= 15, "on time", "delayed")
```

**NaN trap:** `NaN <= 15` is False, so QH402 becomes "delayed". If missing delay should be "unknown", handle it explicitly (see np.select) or use `.fillna()` first, as the statement says.

## 3. Many outcomes: np.select

```python
conditions = [
    df["delay_min"].isna(),
    df["delay_min"] <= 15,
    df["delay_min"] <= 60,
]
choices = ["unknown", "on time", "late"]
df["status"] = np.select(conditions, choices, default="very late")
```

Like SQL `CASE`: the first true condition wins, so order matters. All choices should have the same type (all strings or all numbers).

## 4. Lookups: map with a dict or Series

```python
family = {"A321neo": "A320 family", "A320": "A320 family", "A350-900": "A350", "B787-9": "787"}
df["family"] = df["aircraft"].map(family)
```

- Keys not in the dict become **NaN**. Add `.fillna("Other")` when the statement wants a default.
- `map` can take a Series (index = key): `df["aircraft"].map(seat_price_by_aircraft)`.
- `replace(dict)` is different: values not in the dict are kept unchanged.

## 5. Binning numbers: pd.cut and pd.qcut

**cut** = fixed edges you choose:

![pd.cut (equal width) vs pd.qcut (equal count)](/lessons/vectorized-ops-apply-map/cut-vs-qcut.svg)

```python
df["distance_band"] = pd.cut(
    df["distance_km"],
    bins=[0, 800, 1500, float("inf")],
    labels=["short", "medium", "long"],
    right=True,              # intervals (0, 800], (800, 1500], (1500, inf]
)
```

- `right=True` (default) means the right edge is included: 800 is "short". `right=False` gives `[0, 800)`, so 800 becomes "medium".
- A value equal to the first edge (0) falls **outside** `(0, 800]` → NaN, unless you add `include_lowest=True`.

**qcut** = edges from quantiles, equal-sized groups:

```python
df["lf_quartile"] = pd.qcut(df["load_factor"], q=4, labels=["Q1", "Q2", "Q3", "Q4"])
```

Many identical values can make two quantile edges equal; `duplicates="drop"` avoids the error but gives fewer bins. The result is a `Categorical`; use `.astype(str)` if the expected output is plain text.

## 6. Limits: clip

```python
df["compensation"] = (df["delay_min"] - 60).clip(lower=0) * 10_000          # never negative
df["capped_comp"]  = df["compensation"].clip(upper=500_000)                  # maximum 500k
```

`clip` replaces `np.where(x < 0, 0, x)` and keeps NaN as NaN.

## 7. apply: when you really need custom logic

```python
def message(row):
    if pd.isna(row["delay_min"]):
        return f"{row['flight_no']}: no data"
    return f"{row['flight_no']}: {int(row['delay_min'])} min late" if row["delay_min"] > 0 else f"{row['flight_no']}: on time"

df["status_message"] = df.apply(message, axis=1)
```

- `axis=1` passes one **row** at a time (a Series indexed by column names).
- `Series.apply(func)` passes each value of one column.
- `apply` is a Python loop: fine for small data or text building, slow on millions of rows. Prefer vectorized tools when they exist.

## 8. String building, vectorized

```python
df["label"] = df["flight_no"] + " (" + df["aircraft"] + ")"
df["route"] = df["origin"].str.upper() + "-" + df["destination"].str.upper()
```

Numbers must be converted first: `df["seats"].astype(str)`.

## 9. Combining flags

```python
df["is_full"] = df["passengers"] >= df["seats"]
df["needs_review"] = df["is_full"] & (df["delay_min"] > 30)
df["flags"] = np.where(df["needs_review"], "review", "")
```

Boolean columns can be summed: `df["is_full"].sum()` = number of full flights; `.mean()` = share.

## Choosing the tool

| Need | Tool |
|---|---|
| Formula | arithmetic on columns |
| 2 outcomes | `np.where` |
| 3+ outcomes | `np.select` |
| Value → value lookup | `map` (dict/Series) |
| Fixed numeric bands | `pd.cut` |
| Equal-sized groups | `pd.qcut` |
| Floor / ceiling | `clip` |
| Anything else | `apply` (last resort) |

## Checklist

- NaN handled before the comparison (np.where / np.select treat NaN as False)?
- `map` keys complete, or a default with fillna?
- `cut` edges: right-closed or left-closed, include_lowest?
- Categorical output converted to str if needed?
- `apply(axis=1)` only when no vectorized tool fits?
