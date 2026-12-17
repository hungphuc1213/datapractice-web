# Grade KPI Attainment

> Topic: **Conditions & Logic** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Store managers get a grade from their KPI attainment.

## Function

```python
def kpi_grades(attainments):
    ...
```

## Arguments

- **`attainments`**: a list of values (float): actual / target, e.g. 0.93

## Requirements

- A from 1.0 (100%), B from 0.9, C from 0.75, D below 0.75.
- The boundaries belong to the higher grade (0.9 is B).

## Return

A list of letters 'A'-'D'.

## Example (Test case 1)

```python
attainments = [0.653, 0.9, 0.923, 0.75, ...]  # first 4 of 6

>>> kpi_grades(attainments)
['D', 'B', 'B', 'C', 'A', 'D']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
