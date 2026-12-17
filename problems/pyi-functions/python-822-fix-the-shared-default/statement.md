# Fix the Shared Default Argument

> Topic: **Functions in Depth** · Difficulty: **medium** · Exercise: **Fix the bug** · Language: **Python**

## Task

`book(seat, booked=[])` should start a new booking list for each customer, but every customer sees the seats of the previous ones.

The starter code runs but gives wrong results. Find the bug and fix it.

## Function

```python
def book(seat, booked=...):
    ...
```

The grader runs your code through a small driver `run_bookings(seats)` on the data below and compares what it collects.

## Arguments

- **`seats`**: a list of values (str): seat chosen by one customer

## Requirements

- `book(seat)` returns a new list with only that seat; `book(seat, existing)` adds the seat to `existing` and returns it.
- The grader calls `book(seat)` once per customer and collects the results.
- Fix the default argument.

## Return

Each call returns a list of seats.

## Example (Test case 1)

```python
seats = ['D12', 'E12', 'D3']

>>> run_bookings(seats)
[['D12'], ['E12'], ['D3']]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
