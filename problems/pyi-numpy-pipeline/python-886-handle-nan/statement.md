# Handle Missing Readings (NaN)

> Topic: **NumPy & a Mini Data Pipeline** · Difficulty: **medium** · Exercise: **Fix the bug** · Language: **Python**

## Task

When the sensor goes offline, readings are missing (NaN). The summary now shows `nan` everywhere.

The starter code runs but gives wrong results. Find the bug and fix it.

## Function

```python
def nan_summary(temps):
    ...
```

## Arguments

- **`temps`**: a NumPy array (float): temperature reading (°C), empty when the sensor was offline

## Requirements

- Return `{'missing': n, 'mean': x, 'max': y}` ignoring NaN; mean rounded to 2 decimals.
- Fix the starter with `np.isnan`, `np.nanmean`, `np.nanmax`.

## Return

A dict.

## Example (Test case 1)

```python
temps = np.array([3.9, 8.7, 9.3, 5.3, 2.2, 5.4, nan, 3.1, 8.4, nan, 1.9, 6.9, 1.9,
       4. , 3. , 3.4, 5. , 4. , 4.3, 7.9, nan, 5.9, 1.6, nan])

>>> nan_summary(temps)
{'missing': 4, 'mean': 4.8, 'max': 9.3}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
