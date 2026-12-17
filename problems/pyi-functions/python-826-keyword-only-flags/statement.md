# Keyword-Only Flags

> Topic: **Functions in Depth** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

`ticket_price(90000, True, False)` is unreadable. Make the two flags keyword-only: `ticket_price(90000, member=True)`.

## Function

```python
def ticket_price(base, *, member=False, student=False):
    ...
```

The grader runs your code through a small driver `run_prices(customers)` on the data below and compares what it collects.

## Arguments

- **`customers`**: a list of dicts, one per row:
    - `base` (int): base ticket price
    - `member` (bool): loyalty member
    - `student` (bool): student

## Requirements

- Signature: `def ticket_price(base, *, member=False, student=False)`.
- Members get 10% off, students 20% off; both → only the bigger discount (20%).
- Round to whole đồng. The grader also checks that a positional call `ticket_price(90000, True)` raises `TypeError`.

## Return

The grader returns `{'prices': [...], 'keyword_only': True}`.

## Example (Test case 1)

```python
customers = [{'base': 90000, 'member': False, 'student': False},
 {'base': 75000, 'member': False, 'student': True},
 {'base': 75000, 'member': True, 'student': False},
 {'base': 75000, 'member': False, 'student': False},
 {'base': 90000, 'member': True, 'student': True}]

>>> run_prices(customers)
{'prices': [90000, 60000, 67500, 75000, 72000], 'keyword_only': True}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
