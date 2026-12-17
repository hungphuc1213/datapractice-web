# Top 5 Without Sorting Everything (heapq)

> Topic: **The collections Module** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

With millions of videos, sorting everything to show 5 is wasteful. `heapq.nlargest` keeps only the best ones.

## Function

```python
def top_videos(videos):
    ...
```

## Arguments

- **`videos`**: a list of dicts, one per row:
    - `title` (str): show title
    - `views` (int): views this week

## Requirements

- The 5 most viewed videos as `(title, views)`, most viewed first; ties → title A→Z.
- Use `heapq.nlargest`; `sorted` is not allowed.

## Return

A list of 5 tuples.

## Example (Test case 1)

```python
videos = [{'title': 'Lotus Code', 'views': 39400},
 {'title': 'Neon Alley', 'views': 39400},
 {'title': 'Hanoi Heist', 'views': 30700},
 {'title': 'Red River', 'views': 15900}, ...]  # first 4 of 12

>>> top_videos(videos)
[('Lotus Code', 39400),
 ('Neon Alley', 39400),
 ('Tide Line', 39200),
 ('Hanoi Heist', 30700),
 ('Saigon Diaries', 19700)]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
