# Merge Two Catalogs

> Topic: **Lists & Tuples** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Two stores merge their catalogs for the new website.

## Function

```python
def merge_catalogs(store_a, store_b):
    ...
```

## Arguments

- **`store_a`**: a list of values (str): title sold in store A
- **`store_b`**: a list of values (str): title sold in store B

## Requirements

- Store A's titles first, then store B's.
- Each title once, at its first position (no duplicates).

## Return

A list of titles.

## Example (Test case 1)

```python
store_a = ['Factfulness', 'Grit', 'Thinking Fast', 'Mindset']
store_b = ['Thinking Fast', 'Educated', 'The Lean Startup', 'Dune', ...]  # first 4 of 6

>>> merge_catalogs(store_a, store_b)
['Factfulness',
 'Grit',
 'Thinking Fast',
 'Mindset',
 'Educated',
 'The Lean Startup',
 'Dune',
 'Becoming',
 'The Alchemist']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
