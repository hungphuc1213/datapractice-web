# Most-Watched Genres (Counter)

> Topic: **The collections Module** · Difficulty: **easy** · Exercise: **Refactor** · Language: **Python**

## Task

The starter counts with a dict and sorts by hand. Rewrite it with `collections.Counter`.

## Function

```python
def top_genres(genres, n):
    ...
```

## Arguments

- **`genres`**: a list of values (str): genre of one view
- **`n`**: a single value (int): how many genres to return

## Requirements

- Return the `n` most common genres as `(genre, views)`, most viewed first.
- On a tie keep the genre seen first in the data (what `most_common` does).
- Use `Counter(...).most_common(n)`.

## Return

A list of tuples.

## Example (Test case 1)

```python
genres = ['romance', 'romance', 'action', 'comedy', ...]  # first 4 of 35
n = 4

>>> top_genres(genres, n)
[('romance', 8), ('action', 8), ('drama', 6), ('comedy', 4)]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
