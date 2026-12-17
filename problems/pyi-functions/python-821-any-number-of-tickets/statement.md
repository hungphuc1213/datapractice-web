# Accept Any Number of Tickets (*args)

> Topic: **Functions in Depth** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

Write `group_price(*prices)`: it accepts any number of ticket prices. Groups of 4 or more get 10% off the total.

## Function

```python
def group_price(*prices):
    ...
```

The grader runs your code through a small driver `run_groups(groups)` on the data below and compares what it collects.

## Arguments

- **`groups`**: a list of rows (each a list):
    - `ticket_1` (int): price of ticket 1 (empty if the group is smaller)
    - `ticket_2` (int): price of ticket 2 (empty if the group is smaller)
    - `ticket_3` (int): price of ticket 3 (empty if the group is smaller)
    - `ticket_4` (int): price of ticket 4 (empty if the group is smaller)

## Requirements

- `group_price(90000, 75000)` → 165000; `group_price(90000, 90000, 75000, 65000)` → 288000.
- Round to whole đồng.
- The grader calls your function once per group, e.g. `group_price(*[90000, 75000])`.

## Return

Your function returns one int; the grader collects one result per group.

## Example (Test case 1)

```python
groups = [[90000, 90000, 75000, 65000],
 [65000, 65000, None, None],
 [90000, 75000, 65000, None],
 [75000, 75000, None, None],
 [65000, 90000, 65000, 120000]]

>>> run_groups(groups)
[288000, 130000, 230000, 150000, 306000]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
