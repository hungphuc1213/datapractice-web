# Revenue per Category

> Topic: **Dictionaries & Sets** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

The store manager reviews which categories bring in the money.

## Function

```python
def revenue_by_category(orders):
    ...
```

## Arguments

- **`orders`**: a list of dicts, one per row:
    - `category` (str): category of the item
    - `qty` (int): quantity
    - `price` (int): unit price (VND)

## Requirements

- Revenue of a line = qty × price.
- Return `{category: total revenue}`, categories in order of first appearance.

## Return

A dict.

## Example (Test case 1)

```python
orders = [{'category': 'household', 'qty': 5, 'price': 112000},
 {'category': 'grocery', 'qty': 3, 'price': 44000},
 {'category': 'grocery', 'qty': 3, 'price': 99000},
 {'category': 'dairy', 'qty': 1, 'price': 94000}, ...]  # first 4 of 9

>>> revenue_by_category(orders)
{'household': 560000, 'grocery': 1900000, 'dairy': 370000, 'drinks': 290000}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
