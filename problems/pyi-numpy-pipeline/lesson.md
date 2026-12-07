# NumPy & a Mini Data Pipeline

NumPy arrays hold many numbers of one type and compute on all of them at once. pandas is built on NumPy, so the ideas here (vectorization, masks, NaN, axes) are exactly what you will use with DataFrames in the next course.

## 1. Arrays

```python
import numpy as np

temps = np.array([4.2, 5.1, 9.3, 1.8])
temps.size, temps.mean(), temps.min(), temps.max()
```

In this topic your function receives the data already as a NumPy array.

## 2. Vectorization: no loops

![Loop vs vectorized NumPy](/lessons/pyi-numpy-pipeline/vectorization.svg)

```python
fahrenheit = temps * 9 / 5 + 32        # applies to every element
np.round(fahrenheit, 1).tolist()
```

Vectorized code is shorter and often 10-100× faster than a Python loop.

## 3. Boolean masks

```python
mask = (temps < 2) | (temps > 8)   # array of True / False
mask.sum()                          # how many are out of range
temps[mask]                         # only those readings
```

Use `|` (or), `&` (and), `~` (not), and always put parentheses around each comparison.

## 4. np.where: labels

```python
np.where(temps > 8, "warning", "ok")
np.where(alert, "alert", np.where(warning, "warning", "ok"))   # nest from the most severe
```

## 5. Axes

For a 2-D array (rows = warehouses, columns = hours):

![NumPy axis 0 vs axis 1](/lessons/pyi-numpy-pipeline/axes.svg)

```python
grid.mean(axis=1)   # one value per row (collapse the columns)
grid.mean(axis=0)   # one value per column (collapse the rows)
```

## 6. NaN: missing numbers

Any calculation with `NaN` gives `NaN`. Use the NaN-aware functions:

```python
np.isnan(temps).sum()     # how many are missing
np.nanmean(temps)         # mean of the available values
temps[~np.isnan(temps)]   # keep the available values
```

Replacing NaN with 0 is usually wrong: a missing temperature is not 0 °C.

## 7. A pipeline

A typical analysis script has the same steps you will use in pandas:

1. **Load**: read the raw records.
2. **Clean**: convert types, mark missing values as NaN.
3. **Group**: split the data by a key (warehouse).
4. **Compute**: KPIs with array methods and masks.
5. **Report**: one tidy row per group, sorted.

Keep each step a small function so you can test it alone.

## Key takeaways

- Arrays compute element-wise; avoid Python loops.
- Masks filter and count; `np.where` labels.
- `axis=1` per row, `axis=0` per column.
- Treat NaN explicitly with `np.isnan` and `np.nan...` functions.
