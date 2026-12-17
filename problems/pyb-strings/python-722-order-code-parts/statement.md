# Split Order Codes

> Topic: **Working with Strings** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

Every order code has three parts separated by `-`: city, order number and warehouse.

## Function

```python
def code_parts(codes):
    ...
```

## Arguments

- **`codes`**: a list of values (str): order code like 'HCM-00123-B' (city, number, warehouse)

## Requirements

- For each code return a tuple `(city, number, warehouse)`.
- The number must be an `int` (`'00123'` → `123`).

## Return

A list of tuples `(str, int, str)`, one per code.

## Example (Test case 1)

```python
codes = ['CT-82022-A', 'DN-18769-C', 'HP-18013-A', 'DN-20109-B', ...]  # first 4 of 8

>>> code_parts(codes)
[('CT', 82022, 'A'),
 ('DN', 18769, 'C'),
 ('HP', 18013, 'A'),
 ('DN', 20109, 'B'),
 ('CT', 9657, 'A'),
 ('CT', 15221, 'A'),
 ('HCM', 95127, 'A'),
 ('HP', 98411, 'B')]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
