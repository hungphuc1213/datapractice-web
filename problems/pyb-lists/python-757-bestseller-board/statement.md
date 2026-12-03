# Bestseller board

> Topic: **Lists & Tuples** · Difficulty: **hard** · Exercise: **Mini case** · Language: **Python**

## Task

Build the top-5 board by revenue for the store window.

## Function

```python
def bestseller_board(books):
    ...
```

## Arguments

- **`books`**: a list of dicts, one per row:
    - `title` (str): book title
    - `sold` (int): copies sold this month
    - `price` (int): price (VND)

## Requirements

- Revenue = sold × price.
- Sort by revenue, highest first; equal revenue → title A→Z.
- Return the first 5 as tuples `(rank, title, revenue)` with rank 1-5.

## Return

A list of 5 tuples.

## Example (Test case 1)

```python
books = [{'title': 'Thinking Fast', 'sold': 58, 'price': 108000},
 {'title': 'Deep Work', 'sold': 58, 'price': 108000},
 {'title': 'Sapiens', 'sold': 29, 'price': 248000},
 {'title': 'Factfulness', 'sold': 25, 'price': 135000}, ...]  # first 4 of 10

>>> bestseller_board(books)
[(1, 'Mindset', 7375000),
 (2, 'Sapiens', 7192000),
 (3, 'Deep Work', 6264000),
 (4, 'Thinking Fast', 6264000),
 (5, 'Atomic Habits', 4920000)]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
