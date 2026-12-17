# Don't Mutate the Input

> Topic: **Functions in Depth** · Difficulty: **medium** · Exercise: **Fix the bug** · Language: **Python**

## Task

`with_fee(bookings)` should return new records with a `total` that includes a 5,000 đ fee per ticket. It also changes the caller's data, which later breaks the finance report.

The starter code runs but gives wrong results. Find the bug and fix it.

## Function

```python
def with_fee(bookings):
    ...
```

The grader runs your code through a small driver `run_with_fee(bookings)` on the data below and compares what it collects.

## Arguments

- **`bookings`**: a list of dicts, one per row:
    - `booking_id` (str): booking id
    - `price` (int): ticket price
    - `tickets` (int): number of tickets

## Requirements

- `total` = (price + 5000) × tickets.
- Return new dicts with every original key plus `total`; leave `bookings` unchanged.
- The grader also checks that the input is unchanged after the call.

## Return

A dict `{'rows': [...], 'input_unchanged': True}` (built by the grader).

## Example (Test case 1)

```python
bookings = [{'booking_id': 'B001', 'price': 90000, 'tickets': 6},
 {'booking_id': 'B002', 'price': 90000, 'tickets': 5},
 {'booking_id': 'B003', 'price': 90000, 'tickets': 2},
 {'booking_id': 'B004', 'price': 75000, 'tickets': 4}]

>>> run_with_fee(bookings)
{'rows': [('B001', 90000, 570000),
          ('B002', 90000, 475000),
          ('B003', 90000, 190000),
          ('B004', 75000, 320000)],
 'input_unchanged': True}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
