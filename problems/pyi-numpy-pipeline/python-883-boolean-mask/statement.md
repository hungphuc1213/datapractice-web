# Filter With a Boolean Mask

> Topic: **NumPy & a Mini Data Pipeline** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

Vaccines and fresh food must stay between 2 °C and 8 °C.

## Function

```python
def out_of_range(temps):
    ...
```

## Arguments

- **`temps`**: a NumPy array (float): temperature reading (°C)

## Requirements

- Readings < 2 or > 8 are out of range (2 and 8 are fine).
- Return `(count_out, pct_out)` with the percentage rounded to 1 decimal.
- Use a boolean mask: `(temps < 2) | (temps > 8)`.

## Return

A tuple `(int, float)`.

## Example (Test case 1)

```python
temps = np.array([4.7, 2.6, 7.7, 1.7, 4.2, 5.2, 3.5, 4.3, 6.4, 5.2, 9.7, 4.6, 4.9,
       7.6, 7.3, 8. , 4.4, 6.4, 2.7, 4.4, 3.7, 5.9, 7.6, 4.6, 4.8, 7.1,
       3.6, 7.9, 1. , 4.5, 5.1, 4.6, 4.1, 3.1, 0.9, 3.1, 6.1, 6. ])

>>> out_of_range(temps)
(4, 10.5)
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
