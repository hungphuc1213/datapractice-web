# Promotion engine

> Topic: **Functions in Depth** · Difficulty: **hard** · Exercise: **Mini case** · Language: **Python**

## Task

Promotions stack in priority order, but the total discount may never exceed 50% of the original price.

## Function

```python
def promotions(prices, rules):
    ...
```

## Arguments

- **`prices`**: a list of values (int): ticket price before promotions
- **`rules`**: a list of dicts, one per row:
    - `name` (str): promotion name
    - `priority` (int): 1 = applied first
    - `kind` (str): 'pct' (percent off the current price) or 'fixed' (đồng off)
    - `value` (int): percent or amount

## Requirements

- Apply the rules from priority 1 upward to the current price ('pct' multiplies, 'fixed' subtracts).
- Floor: the final price is at least 50% of the original price.
- Round the final price to whole đồng.
- For each price return `(original, final, 'NAME1+NAME2+...')` listing the applied rules in order.

## Return

A list of tuples.

## Example (Test case 1)

```python
prices = [120000, 90000, 90000, 180000]
rules = [{'name': 'WEEKDAY', 'priority': 1, 'kind': 'pct', 'value': 15},
 {'name': 'MEMBER', 'priority': 2, 'kind': 'pct', 'value': 10},
 {'name': 'COMBO', 'priority': 3, 'kind': 'fixed', 'value': 20000},
 {'name': 'STUDENT', 'priority': 4, 'kind': 'pct', 'value': 20}]

>>> promotions(prices, rules)
[(120000, 60000, 'WEEKDAY+MEMBER+COMBO+STUDENT'),
 (90000, 45000, 'WEEKDAY+MEMBER+COMBO+STUDENT'),
 (90000, 45000, 'WEEKDAY+MEMBER+COMBO+STUDENT'),
 (180000, 94160, 'WEEKDAY+MEMBER+COMBO+STUDENT')]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
