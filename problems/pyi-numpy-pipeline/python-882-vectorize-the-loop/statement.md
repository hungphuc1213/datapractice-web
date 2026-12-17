# Vectorize the Loop

> Topic: **NumPy & a Mini Data Pipeline** · Difficulty: **easy** · Exercise: **Refactor** · Language: **Python**

## Task

The starter converts readings one by one in a loop. NumPy can do it on the whole array at once.

## Function

```python
def to_fahrenheit(temps):
    ...
```

## Arguments

- **`temps`**: a NumPy array (float): temperature reading (°C)

## Requirements

- °F = °C × 9 / 5 + 32, rounded to 1 decimal (`np.round`).
- Return a list (`.tolist()`).
- `for` loops (and comprehensions) are not allowed.

## Return

A list of floats.

## Example (Test case 1)

```python
temps = np.array([3.9, 8.7, 9.3, 5.3, 2.2, 5.4, 5.1, 3.1, 8.4, 7.2, 1.9, 6.9, 1.9,
       4. , 3. , 3.4, 5. , 4. , 4.3, 7.9, 4.3, 5.9, 1.6, 5.4])

>>> to_fahrenheit(temps)
[39.0, 47.7, 48.7, 41.5, 36.0, 41.7, 41.2, 37.6, ...]  # 24 items
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
