# Count Unique Customers

> Topic: **Dictionaries & Sets** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

Many receipts belong to the same loyal customers. How many different customers came today?

## Function

```python
def unique_customers(customer_ids):
    ...
```

## Arguments

- **`customer_ids`**: a list of values (str): customer id of one receipt

## Requirements

- Count each customer id once.
- Hint: a `set` keeps only unique values.

## Return

An `int`.

## Example (Test case 1)

```python
customer_ids = ['C014', 'C022', 'C016', 'C021', ...]  # first 4 of 11

>>> unique_customers(customer_ids)
9
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
