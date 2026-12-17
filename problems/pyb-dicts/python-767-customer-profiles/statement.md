# Build Customer Profiles

> Topic: **Dictionaries & Sets** · Difficulty: **hard** · Exercise: **Mini case** · Language: **Python**

## Task

CRM needs a small profile per customer.

## Function

```python
def customer_profiles(orders):
    ...
```

## Arguments

- **`orders`**: a list of dicts, one per row:
    - `customer` (str): customer id
    - `category` (str): category bought
    - `amount` (int): amount of the order (VND)

## Requirements

- For each customer: `orders` (number of orders), `total` (sum of amounts) and `top_category` (the category with the highest spend; on a tie, the one that reached it first in the data order).
- Customers sorted by id.

## Return

A dict `{customer: {'orders': int, 'total': int, 'top_category': str}}`.

## Example (Test case 1)

```python
orders = [{'customer': 'C05', 'category': 'grocery', 'amount': 315000},
 {'customer': 'C02', 'category': 'household', 'amount': 518000},
 {'customer': 'C02', 'category': 'grocery', 'amount': 274000},
 {'customer': 'C02', 'category': 'drinks', 'amount': 386000}, ...]  # first 4 of 14

>>> customer_profiles(orders)
{'C01': {'orders': 2, 'total': 538000, 'top_category': 'grocery'},
 'C02': {'orders': 5, 'total': 1918000, 'top_category': 'fresh'},
 'C03': {'orders': 2, 'total': 224000, 'top_category': 'household'},
 'C04': {'orders': 1, 'total': 414000, 'top_category': 'grocery'},
 'C05': {'orders': 1, 'total': 315000, 'top_category': 'grocery'},
 'C06': {'orders': 3, 'total': 1013000, 'top_category': 'drinks'}}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
