# Build SKU Codes

> Topic: **Working with Strings** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

The warehouse needs a short code for every product variant.

## Function

```python
def build_skus(products):
    ...
```

## Arguments

- **`products`**: a list of dicts, one per row:
    - `category` (str): category name, lower case
    - `size` (str): size: s, m, l, xl
    - `color` (str): color name

## Requirements

- SKU = first 3 letters of the category + `-` + size + `-` + first 3 letters of the color.
- Everything in upper case: `('shirt', 'm', 'black')` → `'SHI-M-BLA'`.

## Return

A list of SKU strings.

## Example (Test case 1)

```python
products = [{'category': 'dress', 'size': 'xl', 'color': 'beige'},
 {'category': 'skirt', 'size': 'm', 'color': 'white'},
 {'category': 'trousers', 'size': 'l', 'color': 'beige'},
 {'category': 'trousers', 'size': 's', 'color': 'navy'}]

>>> build_skus(products)
['DRE-XL-BEI', 'SKI-M-WHI', 'TRO-L-BEI', 'TRO-S-NAV']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
