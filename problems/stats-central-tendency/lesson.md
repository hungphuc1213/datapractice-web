# Central Tendency

"What does a typical day look like?" is the first question behind most reports. Statistics gives several answers, and picking the wrong one is one of the most common mistakes in business reporting.

## 0. pandas refresher for this course

Every problem in Statistics is a pandas `solve()` function. You need four things from Python for Data Analysis (topics 1-3); if any of them is new, do those topics first.

```python
df["cups"].mean()                                    # one number for a column
df[df["store"] == "A"]                               # keep some rows (boolean mask)
df["revenue"] = df["orders"] * df["aov"]             # a new column, row by row
df.groupby("store", as_index=False)["cups"].agg(     # one row per store
    mean_cups="mean", median_cups="median"
)
```

`groupby(...).agg(name="function")` gives one row per group with clean column names; `lambda s: ...` inside `agg` runs your own function on each group's values (for example `lambda s: s.mode().min()`).

## 1. Mean

The **mean** (average) is the sum divided by the count: x̄ = Σx / n.

```python
df["cups"].mean()
```

The mean uses every value, which is its strength and its weakness: one extreme value moves it a lot. Seven salaries of 9, 10, 10, 11, 12, 13 and 85 million VND have a mean of 21.4 million, a number that describes nobody in the team.

## 2. Median

The **median** is the middle value after sorting. With an even count it is the average of the two middle values.

```python
df["cups"].median()      # 9, 10, 12, 20 -> (10 + 12) / 2 = 11
```

The median ignores how far the extreme values are, so it is **robust to outliers**. The salary example above has a median of 11 million, a much better description of a typical salary.

## 3. Mode

The **mode** is the most frequent value. It is the only measure that works for categories (the most common payment method) and it suits discrete scales such as 1–5 star ratings.

```python
df["cups"].mode()        # every most frequent value, sorted; .mode().min() keeps the smallest
```

A column can have several modes; decide in advance how to break ties.

## 4. Mean vs median and skewness

| Shape of the data | Relation | Example |
|---|---|---|
| Symmetric | mean ≈ median | Height, daily cups of a stable store |
| Right-skewed (long tail of large values) | mean > median | Income, order value, delivery time |
| Left-skewed (long tail of small values) | mean < median | Scores on an easy exam |

![In right-skewed data the mean is pulled above the median](/lessons/stats-central-tendency/skew-mean-median-mode.svg)

A large gap between mean and median is a signal: look at the distribution before reporting a single number.

## 5. Weighted average

When groups have different sizes, a plain average of their averages is wrong. The **weighted average** gives each value a weight:

![Weighted average vs average of averages](/lessons/stats-central-tendency/weighted-average.svg)

x̄_w = Σ(wᵢ × xᵢ) / Σwᵢ

Example: App has 100 orders with an AOV of 200k, Web has 400 orders with an AOV of 300k. The average of the two AOVs is 250k, but the real AOV is (100 × 200 + 400 × 300) / 500 = **280k**. The "average of averages" trap appears whenever you average rates or means computed on groups of different size.

```python
(df["orders"] * df["aov"]).sum() / df["orders"].sum()
```

## 6. Trimmed mean

A **trimmed mean** drops a fixed share of the smallest and largest values (for example 10% at each end) before averaging. It sits between the mean and the median: it still uses most of the data but is less sensitive to outliers.

```python
s = df["amount"].sort_values()
k = int(len(s) * 0.1)
s.iloc[k : len(s) - k].mean()
```

## Choosing the right measure

| Situation | Use |
|---|---|
| Symmetric numbers, no extreme values | Mean |
| Skewed numbers or outliers (income, order value, time) | Median |
| Categories or the most common value | Mode |
| Averaging group averages or rates | Weighted average |

## Key takeaways

- The mean uses every value and is pulled by outliers; the median is robust.
- Mean > median usually means a right-skewed distribution.
- Never average averages of groups with different sizes: weight them.
