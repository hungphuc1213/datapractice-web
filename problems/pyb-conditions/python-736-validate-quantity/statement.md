# Validate quantities

> Topic: **Conditions & Logic** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Before an order is saved, every quantity must be checked.

## Function

```python
def check_quantities(quantities):
    ...
```

## Arguments

- **`quantities`**: a list of values (int): quantity typed in an order form (may be empty)

## Requirements

- Empty (`None`) → `'missing'`.
- 0 or negative → `'invalid'`.
- Positive → `'ok'`.
- Careful: 0 is not missing, it is invalid.

## Return

A list of labels.

## Example (Test case 1)

```python
quantities = [0, 10, 6, None, ...]  # first 4 of 9

>>> check_quantities(quantities)
['invalid', 'ok', 'ok', 'missing', 'ok', 'invalid', 'invalid', 'ok', 'ok']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
