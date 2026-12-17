# Parse Money Text

> Topic: **Errors & Data Validation** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

Partners send amounts in many formats: `'1.250.000đ'`, `'250,000 VND'`, `' 99,000.00 '`, `'N/A'`.

## Function

```python
def parse_amounts(texts):
    ...
```

## Arguments

- **`texts`**: a list of values (str): amount typed by users or partners

## Requirements

- Remove spaces, `đ`, `VND`, a trailing `.00`, and the thousands separators `.` / `,`.
- Return an int, or `None` when the text is not a number (catch `ValueError`).

## Return

A list of int / None.

## Example (Test case 1)

```python
texts = ['1.250.000đ', '5.084.000đ', 'N/A', '771000', ...]  # first 4 of 10

>>> parse_amounts(texts)
[1250000, 5084000, None, 771000, 2018000, 6304000, 994000, 1530000, ...]  # 10 items
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
