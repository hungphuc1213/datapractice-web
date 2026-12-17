# Fix the Phone Number Mask

> Topic: **Working with Strings** · Difficulty: **easy** · Exercise: **Fix the bug** · Language: **Python**

## Task

Reports must hide customers' phone numbers: show only the **last 3 digits**, every other digit becomes `*`.

The starter code runs but gives wrong results. Find the bug and fix it.

## Function

```python
def mask_phones(phones):
    ...
```

## Arguments

- **`phones`**: a list of values (str): 10-digit phone number

## Requirements

- `'0912345678'` → `'*******678'` (same length as the number).
- Fix the slicing in the starter code.

## Return

A list of masked numbers (str).

## Example (Test case 1)

```python
phones = ['0786842255', '0514227150', '0988627169', '0361242968']

>>> mask_phones(phones)
['*******255', '*******150', '*******169', '*******968']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
