# Spread & Outliers

Two stores can both average 5,000 USD a day: one earns 4,900–5,100 every day, the other swings between 1,000 and 9,000. The average hides the difference. Measures of **spread** describe it, and they are the basis for spotting outliers.

## 1. Range

Range = max − min. It is easy to explain but depends on only two values, so one extreme value changes it completely.

## 2. Variance and standard deviation

The **variance** is the average squared distance from the mean; the **standard deviation (SD)** is its square root, back in the original unit.

![Same mean, different standard deviation](/lessons/stats-dispersion-outliers/sd-compare.svg)

s² = Σ(x − x̄)² / (n − 1)   s = √s²

- For a **sample** divide by **n − 1** (the sample SD). For a whole population divide by n.
- pandas `Series.std()` uses n − 1 by default; `np.std()` uses n. Mixing them is a classic bug.

```python
df["revenue"].std()          # sample SD (n - 1)
df["revenue"].std(ddof=0)    # population SD (n)
```

## 3. Coefficient of variation

SD is in the unit of the data, so a big store almost always has a bigger SD. The **coefficient of variation** compares spread relative to the mean:

CV = SD / mean × 100%

A store with mean 1,000 and SD 200 (CV 20%) is less stable than a store with mean 5,000 and SD 600 (CV 12%), even though its SD is smaller. Use CV only for positive values measured from a true zero (revenue, time), not for temperatures or scores that can be negative.

## 4. Quartiles and IQR

Quartiles split sorted data into four parts: **Q1** (25th percentile), **Q2** (the median) and **Q3** (75th percentile). The **interquartile range** IQR = Q3 − Q1 covers the middle 50% of the data and, like the median, is robust to outliers.

![Box plot: quartiles, IQR and Tukey fences](/lessons/stats-dispersion-outliers/boxplot-iqr.svg)

```python
q1, q3 = df["minutes"].quantile([0.25, 0.75])
iqr = q3 - q1
```

Different tools interpolate quartiles slightly differently (pandas uses linear interpolation by default); always state the method when results must match.

A **box plot** draws exactly these numbers: the box goes from Q1 to Q3, the line inside is the median, the whiskers reach the furthest points within the fences, and dots beyond them are outliers.

## 5. Outlier rules

| Rule | Outlier if | Good for |
|---|---|---|
| **IQR (Tukey) fences** | x < Q1 − 1.5 × IQR or x > Q3 + 1.5 × IQR | Any shape, skewed data |
| **z-score** | \|z\| > 3 (or 2.5 for small samples), with z = (x − mean) / SD | Roughly symmetric, bell-shaped data |

The z-score says how many SDs a value is from the mean. Because the mean and SD are themselves pulled by outliers, the IQR rule is usually safer on skewed business data.

## 6. Real outlier or data error?

An outlier is a question, not a verdict:

- **Data error**: a birth year of 1890, a price typed with three extra zeros, a negative quantity. Fix or remove it and report the fix.
- **Real but different**: one B2B order 500 times the usual size, Black Friday traffic. Keep it, but analyse it separately or use robust measures (median, IQR).
- **The signal itself**: a sudden spike in failed payments. This is exactly what you were asked to find.

## Key takeaways

- SD measures typical distance from the mean; use the sample SD (n − 1) for samples.
- Compare spread across groups of different size with the CV.
- IQR fences are robust; z-scores assume roughly symmetric data.
- Investigate outliers before removing them.
