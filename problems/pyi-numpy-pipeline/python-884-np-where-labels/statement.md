# Labels with np.where

> Topic: **NumPy & a Mini Data Pipeline** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

The dashboard colours every reading.

## Function

```python
def temp_labels(temps):
    ...
```

## Arguments

- **`temps`**: a NumPy array (float): temperature reading (°C)

## Requirements

- `'alert'` below 0 or above 10, `'warning'` outside 2-8 (but not alert), `'ok'` otherwise.
- Use nested `np.where` (or `np.select`); return a list.

## Return

A list of labels.

## Example (Test case 1)

```python
temps = np.array([ 1.4,  7.9,  5.2,  2.4,  7.5,  7.2,  1.8,  7.4,  3.7,  2.8,  6.6,
        3.4,  1.8,  3.7,  4. ,  4.9,  3.2,  5.4,  5.7,  4.9,  4.9, -0.7,
        5.4,  2.7,  1.4,  4.6,  1.2,  5.3,  8.9,  7.5,  4.2,  2. ])

>>> temp_labels(temps)
['warning', 'ok', 'ok', 'ok', 'ok', 'ok', 'warning', 'ok', ...]  # 32 items
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
