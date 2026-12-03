# Dense rank

> Topic: **The collections Toolkit** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

The chart shows a rank for every show; equal views share a rank, and the next rank follows without gaps (1, 1, 2...).

## Function

```python
def dense_rank(shows):
    ...
```

## Arguments

- **`shows`**: a list of dicts, one per row:
    - `title` (str): show title
    - `views` (int): views

## Requirements

- Sort by views (high → low), then title A→Z.
- Return `(rank, title, views)` with a dense rank.

## Return

A list of tuples.

## Example (Test case 1)

```python
shows = [{'title': 'Hanoi Heist', 'views': 2100},
 {'title': 'Lotus Code', 'views': 900},
 {'title': 'Bamboo Wall', 'views': 1500},
 {'title': 'Red River', 'views': 900}, ...]  # first 4 of 7

>>> dense_rank(shows)
[(1, 'Monsoon', 3000),
 (1, 'Ocean Glass', 3000),
 (1, 'Tide Line', 3000),
 (2, 'Hanoi Heist', 2100),
 (3, 'Bamboo Wall', 1500),
 (4, 'Lotus Code', 900),
 (4, 'Red River', 900)]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
