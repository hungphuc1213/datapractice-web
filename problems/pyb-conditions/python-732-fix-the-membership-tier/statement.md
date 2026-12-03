# Fix the membership tier

> Topic: **Conditions & Logic** · Difficulty: **easy** · Exercise: **Fix the bug** · Language: **Python**

## Task

Gold from 10,000,000 đ, Silver from 5,000,000 đ, Member below that. The code gives almost everyone the same tier.

The starter code runs but gives wrong results. Find the bug and fix it.

## Function

```python
def tiers(spends):
    ...
```

## Arguments

- **`spends`**: a list of values (int): amount spent this year (VND)

## Requirements

- Return `'Gold'`, `'Silver'` or `'Member'` for each customer.
- Fix the order of the conditions.

## Return

A list of tier names.

## Example (Test case 1)

```python
spends = [10000000, 10800000, 8200000, 4500000, ...]  # first 4 of 6

>>> tiers(spends)
['Gold', 'Gold', 'Silver', 'Member', 'Silver', 'Silver']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
