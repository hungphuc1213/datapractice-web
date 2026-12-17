# Convert Numbers Stored as Text

> Topic: **Python Basics: Variables, Types & Operators** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

The point-of-sale export stores numbers as text. Add the morning and afternoon cups.

## Function

```python
def add_text_numbers(a, b):
    ...
```

## Arguments

- **`a`**: a single value (str): cups sold in the morning, as text, e.g. '120'
- **`b`**: a single value (str): cups sold in the afternoon, as text

## Requirements

- Convert both values with `int()` before adding.
- Return a number.

## Return

An `int`: total cups.

## Example (Test case 1)

```python
a = '191'
b = '474'

>>> add_text_numbers(a, b)
665
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
