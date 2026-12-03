# Add 8% VAT

> Topic: **Python Basics: Variables, Types & Operators** · Difficulty: **easy** · Exercise: **Fill in the blanks** · Language: **Python**

## Task

The bill is shown before VAT. Complete the function that adds 8% VAT and rounds to whole đồng.

The starter code has blanks `___`: replace each one so the function works.

## Function

```python
def add_vat(amount):
    ...
```

## Arguments

- **`amount`**: a single value (int): bill before VAT (VND)

## Requirements

- Bill with VAT = amount × 1.08.
- Round the **final** result to 0 decimals with `round()`.

## Return

An `int`: the bill with VAT.

## Example (Test case 1)

```python
amount = 404768

>>> add_vat(amount)
437149
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
