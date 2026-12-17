# Titles Grouped by User (defaultdict)

> Topic: **The collections Module** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

The recommendation team needs each user's viewing history.

## Function

```python
def titles_by_user(views):
    ...
```

## Arguments

- **`views`**: a list of dicts, one per row:
    - `user` (str): user id
    - `title` (str): show watched

## Requirements

- `{user: [titles in viewing order]}` (repeats kept).
- Users sorted A→Z.
- Use `collections.defaultdict(list)`.

## Return

A dict of lists.

## Example (Test case 1)

```python
views = [{'user': 'U03', 'title': 'Bamboo Wall'},
 {'user': 'U03', 'title': 'Neon Alley'},
 {'user': 'U05', 'title': 'Monsoon'},
 {'user': 'U03', 'title': 'Bamboo Wall'}, ...]  # first 4 of 14

>>> titles_by_user(views)
{'U01': ['Bamboo Wall'],
 'U02': ['Neon Alley'],
 'U03': ['Bamboo Wall',
         'Neon Alley',
         'Bamboo Wall',
         'Mekong Nights',
         'Ocean Glass',
         'Neon Alley',
         'Pho Stories'],
 'U04': ['Hanoi Heist'],
 'U05': ['Monsoon'],
 'U06': ['Neon Alley', 'Lotus Code', 'Ocean Glass']}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
