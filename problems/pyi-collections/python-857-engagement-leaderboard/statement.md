# Engagement leaderboard

> Topic: **The collections Toolkit** · Difficulty: **hard** · Exercise: **Mini case** · Language: **Python**

## Task

The content team's weekly engagement snapshot.

## Function

```python
def engagement(events):
    ...
```

## Arguments

- **`events`**: a list of dicts, one per row:
    - `user` (str): user id
    - `title` (str): show watched
    - `minutes` (int): minutes watched
    - `day` (int): day of the month (1-14)

## Requirements

- `top_titles`: the 3 titles with the most minutes (ties: title A→Z).
- `top_users`: the 3 users with the most minutes (ties: user A→Z).
- `returning_pct`: % of users active on 2 or more different days, 1 decimal.
- `avg_minutes_per_user`: total minutes / users, 1 decimal.
- Return a dict with these keys in this order.

## Return

A dict.

## Example (Test case 1)

```python
events = [{'user': 'U07', 'title': 'Pho Stories', 'minutes': 59, 'day': 12},
 {'user': 'U06', 'title': 'Saigon Diaries', 'minutes': 21, 'day': 8},
 {'user': 'U07', 'title': 'Lotus Code', 'minutes': 20, 'day': 7},
 {'user': 'U04', 'title': 'Lotus Code', 'minutes': 73, 'day': 3}, ...]  # first 4 of 34

>>> engagement(events)
{'top_titles': ['Lotus Code', 'Ocean Glass', 'Mekong Nights'],
 'top_users': ['U07', 'U03', 'U12'],
 'returning_pct': 81.8,
 'avg_minutes_per_user': 157.2}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
