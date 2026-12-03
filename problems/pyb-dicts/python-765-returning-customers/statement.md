# Returning, new and lost customers

> Topic: **Dictionaries & Sets** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Compare the customers of March and April.

## Function

```python
def customer_flow(march, april):
    ...
```

## Arguments

- **`march`**: a list of values (str): customer who bought in March
- **`april`**: a list of values (str): customer who bought in April

## Requirements

- `returning`: bought in both months.
- `new`: bought in April but not in March.
- `lost`: bought in March but not in April.
- Return the three counts in a dict, keys in this order.

## Return

A dict `{'returning': int, 'new': int, 'lost': int}`.

## Example (Test case 1)

```python
march = ['C016', 'C012', 'C011', 'C027', ...]  # first 4 of 9
april = ['C024', 'C022', 'C018', 'C006', ...]  # first 4 of 8

>>> customer_flow(march, april)
{'returning': 3, 'new': 5, 'lost': 6}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
