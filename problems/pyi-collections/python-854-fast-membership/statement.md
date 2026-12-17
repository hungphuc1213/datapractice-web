# Fast Membership Checks With a Set

> Topic: **The collections Module** · Difficulty: **medium** · Exercise: **Refactor** · Language: **Python**

## Task

Bot accounts inflate view counts. `x in big_list` scans the whole list for every view; a set answers instantly.

## Function

```python
def clean_view_count(views, banned):
    ...
```

## Arguments

- **`views`**: a list of values (str): user of one view
- **`banned`**: a list of values (str): banned (bot) account

## Requirements

- Return `(clean_views, bot_views)`: views by non-banned users and by banned users.
- Turn `banned` into a `set` before the loop (`set(...)` is required).

## Return

A tuple `(int, int)`.

## Example (Test case 1)

```python
views = ['U01396', 'U01869', 'U02978', 'U02302', ...]  # first 4 of 2968
banned = ['U01993', 'U02885', 'U01224', 'U00283', ...]  # first 4 of 240

>>> clean_view_count(views, banned)
(2723, 245)
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
