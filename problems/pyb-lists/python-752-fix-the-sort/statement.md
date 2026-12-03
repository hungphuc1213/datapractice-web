# Fix the sort

> Topic: **Lists & Tuples** · Difficulty: **easy** · Exercise: **Fix the bug** · Language: **Python**

## Task

The catalog page should list titles A→Z, but the function returns nothing.

The starter code runs but gives wrong results. Find the bug and fix it.

## Function

```python
def sorted_titles(titles):
    ...
```

## Arguments

- **`titles`**: a list of values (str): book title

## Requirements

- Return the titles sorted alphabetically.
- Find why the starter code returns `None`.

## Return

A list of titles.

## Example (Test case 1)

```python
titles = ['Educated', 'Mindset', 'Becoming', 'Zero to One', ...]  # first 4 of 6

>>> sorted_titles(titles)
['Becoming', 'Deep Work', 'Educated', 'Mindset', 'Outliers', 'Zero to One']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
