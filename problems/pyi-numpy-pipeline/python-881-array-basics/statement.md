# NumPy Array Basics

> Topic: **NumPy & a Mini Data Pipeline** · Difficulty: **easy** · Exercise: **Fill in the blanks** · Language: **Python**

## Task

A fridge sensor sends readings as a NumPy array. Summarise them with array methods.

The starter code has blanks `___`: replace each one so the function works.

## Function

```python
def temp_stats(temps):
    ...
```

## Arguments

- **`temps`**: a NumPy array (float): temperature reading (°C)

## Requirements

- Return `(count, mean, min, max)` with mean rounded to 2 decimals.
- Use `.size`, `.mean()`, `.min()`, `.max()`.

## Return

A tuple.

## Example (Test case 1)

```python
temps = np.array([3.9, 8.7, 9.3, 5.3, 2.2, 5.4, 5.1, 3.1, 8.4, 7.2, 1.9, 6.9, 1.9,
       4. , 3. , 3.4, 5. , 4. , 4.3, 7.9, 4.3, 5.9, 1.6, 5.4])

>>> temp_stats(temps)
(24, 4.92, 1.6, 9.3)
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
