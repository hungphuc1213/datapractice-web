# Format Money Amounts

> Topic: **Working with Strings** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

Invoices show amounts with a comma every three digits and the unit `đ`.

## Function

```python
def format_vnd(amounts):
    ...
```

## Arguments

- **`amounts`**: a list of values (int): amount in đồng

## Requirements

- `1250000` → `'1,250,000 đ'`.
- Use an f-string with the format `{x:,}`.

## Return

A list of formatted strings.

## Example (Test case 1)

```python
amounts = [1121, 8180200, 2040500, 297400]

>>> format_vnd(amounts)
['1,121 đ', '8,180,200 đ', '2,040,500 đ', '297,400 đ']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
