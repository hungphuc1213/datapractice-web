# Fix the item counter

> Topic: **Dictionaries & Sets** · Difficulty: **easy** · Exercise: **Fix the bug** · Language: **Python**

## Task

The receipt groups identical items: `RICE5 x3`. The counter always shows 1.

The starter code runs but gives wrong results. Find the bug and fix it.

## Function

```python
def count_items(items):
    ...
```

## Arguments

- **`items`**: a list of values (str): product code of one scanned item

## Requirements

- Return a dict `{code: count}`, codes in order of first appearance.
- Fix the line that updates the count.

## Return

A dict of counts.

## Example (Test case 1)

```python
items = ['MILK1', 'NOODLE', 'EGG10', 'NOODLE', ...]  # first 4 of 9

>>> count_items(items)
{'MILK1': 4, 'NOODLE': 2, 'EGG10': 1, 'OIL1': 2}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
