# Order total

> Topic: **Python Basics: Variables, Types & Operators** · Difficulty: **easy** · Exercise: **Fill in the blanks** · Language: **Python**

## Task

BeanBox coffee sells drinks by the cup. Complete the function that returns how much a customer pays.

The starter code has blanks `___`: replace each one so the function works.

## Function

```python
def order_total(price, qty):
    ...
```

## Arguments

- **`price`**: a single value (int): price of one cup (VND)
- **`qty`**: a single value (int): number of cups

## Requirements

- Total = price × quantity.
- Return a number (int), not text.

## Return

An `int`: the amount to pay.

## Example (Test case 1)

```python
price = 33000
qty = 5

>>> order_total(price, qty)
165000
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
