# Combining Tables: merge, join & concat

`merge` is pandas' SQL JOIN; `concat` is UNION ALL. The ideas from the SQL joins topic carry over directly: decide which rows must survive, check the keys, and watch for row explosions.

Example tables:

`sessions` (what users watched)

| session_id | user_id | title_id | minutes | device |
|---|---|---|---|---|
| 1 | U1 | T1 | 40 | tv |
| 2 | U1 | T2 | 15 | mobile |
| 3 | U2 | T1 | 60 | tv |
| 4 | U9 | T3 | 20 | mobile |

`users`: U1 (basic), U2 (premium), U3 (basic). `titles`: T1 Drama, T2 Comedy, T4 Docu.

## 1. merge basics

![Join types: inner, left, right, outer](/lessons/combining-dataframes/join-types.svg)

```python
df = sessions.merge(titles, on="title_id", how="inner")
```

| how | keeps | SQL |
|---|---|---|
| `"inner"` (default) | matching keys only | INNER JOIN |
| `"left"` | every left row | LEFT JOIN |
| `"right"` | every right row | RIGHT JOIN |
| `"outer"` | everything from both | FULL OUTER JOIN |
| `"cross"` | every combination | CROSS JOIN |

The default is **inner**: forgetting `how="left"` silently drops unmatched rows.

## 2. Different key names: left_on / right_on

```python
df = sessions.merge(users, left_on="user_id", right_on="id", how="left").drop(columns="id")
```

Both key columns are kept; drop the one you do not need.

## 3. Several keys

```python
ratings.merge(watch_time, on=["user_id", "title_id"], how="inner")
```

Merging on only `user_id` here would pair every rating of a user with every title they watched: wrong and much bigger.

## 4. Anti-join with indicator

"Users who never watched anything":

```python
m = users.merge(sessions[["user_id"]].drop_duplicates(), on="user_id", how="left", indicator=True)
never = m.loc[m["_merge"] == "left_only", ["user_id", "plan"]]          # U3
```

`indicator=True` adds a `_merge` column: `"both"`, `"left_only"`, `"right_only"`. "Orphan sessions" (sessions whose user is unknown) are the `right_only` rows of the same merge done the other way, or simply:

```python
orphans = sessions[~sessions["user_id"].isin(users["user_id"])]      # session 4 (U9)
```

## 5. Keep every entity, fill zeros

"Minutes watched for every title, including titles nobody watched":

```python
mins = sessions.groupby("title_id", as_index=False)["minutes"].sum()
out = titles.merge(mins, on="title_id", how="left")
out["minutes"] = out["minutes"].fillna(0).astype(int)                 # T4 → 0
```

Pattern: **aggregate the fact table first → left-merge onto the full list → fillna(0)**.

## 6. Overlapping column names: suffixes

If both tables have a column `rating`, pandas renames them `rating_x`, `rating_y`. Name them yourself:

```python
title_avg.merge(genre_avg, on="genre", suffixes=("_title", "_genre"))
# columns: rating_title, rating_genre
```

## 7. Validate the relationship

Duplicate keys multiply rows, exactly like a SQL fan-out:

```python
sessions.merge(users, on="user_id", how="left", validate="many_to_one")
```

`validate` raises an error if `users` has a duplicated user_id. Also compare `len()` before and after a left merge: it should not grow when the right side is a lookup table.

## 8. concat: stacking tables

![concat stacks rows, merge adds columns](/lessons/combining-dataframes/concat-vs-merge.svg)

```python
mobile["device"] = "mobile"
tv["device"] = "tv"
all_sessions = pd.concat([mobile, tv], ignore_index=True)
```

- Columns are aligned **by name**; a column missing in one table becomes NaN there.
- `ignore_index=True` gives a fresh 0..n-1 index (otherwise index values repeat).
- `axis=1` places frames side by side by index; for key-based combining prefer `merge`.
- Duplicates are kept (like UNION ALL); add `.drop_duplicates()` only if the statement wants it.

## 9. combine_first: fill gaps from another source

```python
# Plan from the CRM table, falling back to the billing table where CRM is missing
crm = crm.set_index("user_id")
billing = billing.set_index("user_id")
plans = crm["plan"].combine_first(billing["plan"]).reset_index()
```

Values of the first object win; NaN are filled from the second; the index becomes the union of both.

## 10. A 360° view

```python
def solve(users, sessions, ratings):
    watch = sessions.groupby("user_id", as_index=False).agg(
        sessions=("session_id", "count"), minutes=("minutes", "sum"))
    rate = ratings.groupby("user_id", as_index=False).agg(avg_rating=("rating", "mean"))
    out = (users.merge(watch, on="user_id", how="left", validate="one_to_one")
                .merge(rate, on="user_id", how="left", validate="one_to_one"))
    out[["sessions", "minutes"]] = out[["sessions", "minutes"]].fillna(0).astype(int)
    return out.sort_values("user_id", ignore_index=True)
```

Each fact table is aggregated to **one row per user** before merging, so nothing is double-counted.

## Checklist

- `how=` chosen on purpose (default is inner)?
- Right keys, all of them, same dtype on both sides (`"1"` vs `1` never match)?
- Fan-out checked (`validate=`, row counts)? Aggregate before merging.
- Anti-join via `indicator=True` or `~isin`?
- After left merge: fillna(0) where "no record" means zero?
