# Monthly Payout

> Topic: **Functions** · Difficulty: **hard** · Exercise: **Mini case** · Language: **Python**

## Task

Payroll needs every rep's total income for the month. Reuse small functions instead of one long block.

## Function

```python
def monthly_payout(reps):
    ...
```

## Arguments

- **`reps`**: a list of dicts, one per row:
    - `name` (str): sales rep
    - `base` (int): base salary (VND)
    - `sales` (int): sales this month (VND)
    - `target` (int): monthly target (VND)

## Requirements

- Income = base + tiered commission (3% / 5% / 7% bands at 50M and 100M, as in exercise 775) + KPI bonus.
- KPI bonus = 2,000,000 đ when sales ≥ target, else 0.
- Return `{name: income}` sorted by income, highest first (ties: name A→Z).

## Return

A dict `{name: income}`.

## Example (Test case 1)

```python
reps = [{'name': 'Son', 'base': 14000000, 'sales': 90000000, 'target': 90000000},
 {'name': 'My', 'base': 14000000, 'sales': 72000000, 'target': 71000000},
 {'name': 'Khoa', 'base': 17000000, 'sales': 58000000, 'target': 75000000},
 {'name': 'Quynh', 'base': 8000000, 'sales': 160000000, 'target': 93000000}]

>>> monthly_payout(reps)
{'Son': 19500000, 'Khoa': 18900000, 'My': 18600000, 'Quynh': 18200000}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
