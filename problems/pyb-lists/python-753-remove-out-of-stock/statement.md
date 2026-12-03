# Remove out-of-stock books

> Topic: **Lists & Tuples** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

The website must not show books that are out of stock.

## Function

```python
def in_stock_titles(books):
    ...
```

## Arguments

- **`books`**: a list of dicts, one per row:
    - `title` (str): book title
    - `stock` (int): copies in stock

## Requirements

- Keep the titles with `stock > 0`, in the original order.
- Build a **new** list; do not remove items from `books` while looping.

## Return

A list of titles.

## Example (Test case 1)

```python
books = [{'title': 'Thinking Fast', 'stock': 12},
 {'title': 'Deep Work', 'stock': 0},
 {'title': 'Sapiens', 'stock': 8},
 {'title': 'Factfulness', 'stock': 12}, ...]  # first 4 of 10

>>> in_stock_titles(books)
['Thinking Fast',
 'Sapiens',
 'Factfulness',
 'Becoming',
 'Mindset',
 'The Alchemist',
 'Atomic Habits']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
