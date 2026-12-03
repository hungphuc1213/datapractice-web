# Pivot Tables & Reshaping

The same data can be **long** (one row per observation) or **wide** (one row per entity, one column per category). Analysis and charts usually want long data; reports and Excel-style views want wide. Reshaping is moving between the two.

Example `visits` (long):

| member_id | gym | class_type | week | visits |
|---|---|---|---|---|
| M1 | D1 | yoga | 2026-W10 | 2 |
| M1 | D1 | hiit | 2026-W10 | 1 |
| M2 | D1 | yoga | 2026-W11 | 3 |
| M3 | D3 | spin | 2026-W10 | 2 |

## 1. pivot_table: group + spread in one call

![pivot_table: long data to a matrix with totals](/lessons/reshaping-and-pivoting/pivot-table.svg)

```python
pt = pd.pivot_table(
    visits,
    index="gym",            # rows
    columns="class_type",   # new columns
    values="visits",        # what to aggregate
    aggfunc="sum",          # default is "mean"!
    fill_value=0,           # empty combinations → 0
)
```

| gym | hiit | spin | yoga |
|---|---|---|---|
| D1 | 1 | 0 | 5 |
| D3 | 0 | 2 | 0 |

- `aggfunc` defaults to **mean**: forgetting it is a classic wrong answer.
- The result has `gym` as index and `class_type` as the columns' name. To return a flat DataFrame:

```python
pt = pt.reset_index()
pt.columns.name = None          # remove the "class_type" label above the columns
```

- Several functions: `aggfunc=["sum", "mean"]` gives MultiIndex columns; flatten them with
  `pt.columns = [f"{a}_{b}" for a, b in pt.columns]`.

### Totals with margins

```python
pd.pivot_table(visits, index="gym", columns="class_type", values="visits",
               aggfunc="sum", fill_value=0, margins=True, margins_name="Total")
```

Adds a `Total` row and column computed from the **original data** (with mean, the total is the overall mean, not the mean of the row means).

## 2. pivot: reshape without aggregation

```python
wide = weekly.pivot(index="gym", columns="week", values="visits")
```

`pivot` only rearranges; if a (gym, week) pair appears twice it raises "Index contains duplicate entries". Aggregate first or use `pivot_table`.

## 3. melt: wide → long

A survey stored wide:

![melt and pivot: wide ↔ long](/lessons/reshaping-and-pivoting/melt-pivot.svg)

| member_id | gym | score_staff | score_clean | score_equipment |
|---|---|---|---|---|
| M1 | D1 | 4 | 5 | 3 |

```python
long = survey.melt(
    id_vars=["member_id", "gym"],                  # columns to keep
    value_vars=["score_staff", "score_clean", "score_equipment"],
    var_name="aspect",
    value_name="score",
)
long["aspect"] = long["aspect"].str.removeprefix("score_")
```

| member_id | gym | aspect | score |
|---|---|---|---|
| M1 | D1 | staff | 4 |
| M1 | D1 | clean | 5 |
| M1 | D1 | equipment | 3 |

Now "average score per gym and aspect" is a simple `groupby(["gym", "aspect"])["score"].mean()`.

## 4. stack / unstack: moving index levels

```python
s = visits.groupby(["gym", "week"])["visits"].sum()   # Series with a 2-level index
grid = s.unstack("week", fill_value=0)                # week → columns
back = grid.stack()                                   # columns → inner index level
```

`unstack` = pivot of the last (or named) index level; `stack` = the reverse. Useful to find, for example, each gym's best week: `grid.idxmax(axis=1)`.

## 5. crosstab: counting combinations

```python
pd.crosstab(members["gym"], members["main_class"])                       # counts
pd.crosstab(members["gym"], members["main_class"], normalize="index")    # row shares (each row sums to 1)
pd.crosstab(members["gym"], members["main_class"], margins=True)
```

`normalize="index"` → share within each row, `"columns"` → within each column, `True` → of the grand total.

## 6. Lists in cells: explode

```python
# goals = "lose weight, build muscle"
g = members.assign(goal=members["goals"].str.split(r",\s*")).explode("goal")
g["goal"] = g["goal"].str.strip().str.lower()
g["goal"].value_counts()
```

## 7. One-hot columns: get_dummies

```python
dummies = members["goals"].str.get_dummies(sep=", ")     # one 0/1 column per goal
members = members.join(dummies)

pd.get_dummies(members["main_class"], prefix="class", dtype=int)
```

`str.get_dummies(sep=…)` handles multi-value cells directly. Pass `dtype=int` to `pd.get_dummies` if you need 0/1 instead of True/False.

## 8. Weekly pivots with dates

```python
visits["week"] = visits["visited_at"].dt.to_period("W-SUN").dt.start_time.dt.date
weekly = visits.pivot_table(index="gym", columns="week", values="member_id",
                            aggfunc="count", fill_value=0)
```

Count rows with `aggfunc="count"` on any non-null column, or `"nunique"` for distinct members.

## 9. Final report shape

```python
def solve(visits, members):
    df = visits.merge(members[["member_id", "segment"]], on="member_id", how="left")
    out = (df.pivot_table(index="segment", columns="class_type", values="visits",
                          aggfunc="sum", fill_value=0)
             .reset_index())
    out.columns.name = None
    return out[["segment", "hiit", "spin", "yoga"]]       # fixed column order
```

Column order of a pivot is sorted alphabetically; reorder explicitly to match the statement.

## Checklist

- `aggfunc` set explicitly (default is mean)?
- `fill_value=0` for empty combinations if the statement wants 0?
- `reset_index()` + `columns.name = None` for a flat result; MultiIndex columns flattened?
- `pivot` only when keys are unique; otherwise `pivot_table`.
- melt with the right `id_vars`; labels cleaned (prefixes removed)?
- crosstab normalize = index / columns / all as asked.
