# Data Cleaning with pandas

The same cleaning problems you met in SQL appear in pandas, with different tools: duplicated bookings that were "re-sent", missing ratings, city names typed ten ways, prices stored as `"₫120,000"`, phone numbers in every format, skills packed in one text column. Clean data first, then analyse.

Example `bookings`:

| booking_id | customer | city | price | phone | status | skills_needed |
|---|---|---|---|---|---|---|
| B1 | An | " ha noi" | "₫120,000" | "0901 234 567" | Done | "electrical; plumbing" |
| B1 | An | " ha noi" | "₫120,000" | "0901 234 567" | Done | "electrical; plumbing" |
| B2 | Binh | "HN" | "95000" | "+84 912-345-678" | done | "Plumbing" |
| B3 | Chi | "Hồ Chí Minh" | NaN | "84 933 111 222" | CANCELED | NaN |

## 1. Inspect

```python
df.info()                              # dtypes, non-null counts
df.isna().sum()                        # missing per column
df["status"].value_counts(dropna=False)
df.duplicated().sum()                  # exact duplicate rows
df["booking_id"].duplicated().sum()    # duplicate keys
```

## 2. Duplicates

```python
df = df.drop_duplicates()                                   # exact duplicates
df = df.drop_duplicates(subset=["booking_id"], keep="last") # one row per key, latest occurrence
```

To keep the latest version **by a timestamp**, sort first:

```python
df = df.sort_values("sent_at").drop_duplicates("booking_id", keep="last")
```

`keep="first"` / `"last"` / `False` (drop all copies).

## 3. Missing values

```python
df["rating"] = df["rating"].fillna(df["rating"].median())                         # one global value
df["rating"] = df["rating"].fillna(df.groupby("service")["rating"].transform("mean"))  # per group
df = df.dropna(subset=["price"])                                                 # drop rows
```

`groupby(...).transform("mean")` returns a value **aligned with every row**, so it can fill each row with its own group's mean. Decide fill vs drop from the statement; round the filled values if the statement asks.

## 4. Text normalization with .str

```python
df["city"] = (
    df["city"].str.strip()
              .str.lower()
              .str.replace(r"\s+", " ", regex=True)
)
city_map = {"ha noi": "Hanoi", "hn": "Hanoi", "hồ chí minh": "HCMC", "hcm": "HCMC", "sai gon": "HCMC"}
df["city"] = df["city"].replace(city_map)
```

- Always `strip` + `lower` before mapping; otherwise `" Ha Noi"` misses the key.
- `replace(dict)` keeps unknown values; `map(dict)` turns them into NaN. Choose deliberately.
- `.str.title()` capitalizes each word.

## 5. Numbers stored as text

```python
df["price"] = pd.to_numeric(
    df["price"].astype(str).str.replace(r"[^\d.]", "", regex=True),
    errors="coerce",
)
```

`"₫120,000"` → `120000`; anything unparsable becomes NaN (`errors="coerce"`) instead of crashing. Check the result with `df["price"].isna().sum()` to see how many values failed.

Quoted values (`'"95000"'`) are handled by the same regex. If the decimal separator is a comma (`"95,5"`), replace it with a dot first.

## 6. Extracting parts with regex

```python
# '2 units, urgent' → units = 2, urgent = True
df["units"]  = df["note"].str.extract(r"(\d+)\s*units?", expand=False).astype(float)
df["urgent"] = df["note"].str.contains(r"\burgent\b", case=False, na=False)
```

- `str.extract` returns the **first capture group** `( … )`; rows without a match get NaN.
- `\b` = word boundary: `\burgent\b` matches "urgent" and "URGENT!" but not "urgently" or "nonurgent".
- Phone numbers: keep digits, then standardize the prefix:

```python
digits = df["phone"].str.replace(r"\D", "", regex=True)          # '84912345678'
df["phone"] = "0" + digits.str[-9:]                              # '0912345678' (last 9 digits)
```

## 7. Standardizing categories

```python
status_map = {"done": "completed", "completed": "completed", "canceled": "cancelled", "cancelled": "cancelled"}
df["status"] = df["status"].str.strip().str.lower().map(status_map).fillna("other")
counts = df["status"].value_counts().rename_axis("status").reset_index(name="bookings")
```

`value_counts()` returns a Series; `rename_axis(...).reset_index(name=...)` turns it into a tidy two-column DataFrame.

## 8. Multi-value cells: split + explode

![Split a multi-value cell, then explode it into rows](/lessons/cleaning-and-preparing-data/split-explode.svg)

```python
skills = (
    df.assign(skill=df["skills_needed"].str.lower().str.split(r"\s*;\s*"))
      .explode("skill")
)
electricians = skills.loc[skills["skill"].str.strip() == "electrical", "booking_id"].unique()
```

`str.split` gives a list per row; `explode` turns each list element into its own row (NaN stays one NaN row). Compare exact tokens after splitting, instead of `str.contains("electric")`, which would also match "non-electrical".

## 9. Types and dates

```python
df["booked_at"] = pd.to_datetime(df["booked_at"], errors="coerce", dayfirst=True)
df["is_billable"] = df["status"].eq("completed") & df["price"].gt(0)
df["qty"] = df["qty"].astype("Int64")   # integer column that allows NaN
```

## 10. A cleaning pipeline

![A cleaning pipeline, step by step](/lessons/cleaning-and-preparing-data/cleaning-pipeline.svg)

```python
def solve(bookings):
    df = bookings.drop_duplicates().copy()
    df["city"] = df["city"].str.strip().str.lower().replace(city_map)
    df["price"] = pd.to_numeric(df["price"].astype(str).str.replace(r"[^\d.]", "", regex=True), errors="coerce")
    df = df[df["status"].str.lower().str.strip().eq("done")]
    return (df.groupby("city", as_index=False)["price"].sum()
              .rename(columns={"price": "revenue"})
              .sort_values("revenue", ascending=False, ignore_index=True))
```

Use `.copy()` after filtering when you will modify the result, to avoid `SettingWithCopyWarning`.

## Checklist

- Exact duplicates vs one-row-per-key (sort + keep)?
- Fill or drop missing values exactly as the statement says (global vs per group)?
- strip + lower before mapping; replace vs map chosen on purpose?
- Text numbers parsed with regex + `to_numeric(errors="coerce")`?
- Multi-value cells split and exploded, then matched as exact tokens?
