# Aggregate Along an Axis

> Topic: **NumPy & a Mini Data Pipeline** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

A matrix: one row per warehouse, one column per reading time.

## Function

```python
def warehouse_means(grid):
    ...
```

## Arguments

- **`grid`**: a 2-D NumPy array:
    - `h0` (float): reading at hour 0
    - `h4` (float): reading at hour 4
    - `h8` (float): reading at hour 8
    - `h12` (float): reading at hour 12
    - `h16` (float): reading at hour 16
    - `h20` (float): reading at hour 20

## Requirements

- Return `{'by_warehouse': [...], 'by_hour': [...]}`: means of each row and of each column, rounded to 2 decimals.
- Use `.mean(axis=...)`.

## Return

A dict of two lists.

## Example (Test case 1)

```python
grid = np.array([[4.3, 7.5, 8. , 5.2, 3.1, 5.3],
       [5.7, 4.3, 7.9, 7.1, 3.5, 6.9],
       [4.1, 5.5, 4.9, 5.1, 6.2, 5.5],
       [6.3, 8.8, 6.3, 7.4, 4.5, 7.1]])

>>> warehouse_means(grid)
{'by_warehouse': [5.57, 5.9, 5.22, 6.73], 'by_hour': [5.1, 6.52, 6.78, 6.2, 4.32, 6.2]}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
