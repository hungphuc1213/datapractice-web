# SKUs by Category

> Topic: **Dictionaries & Sets** · Difficulty: **hard** · Exercise: **Write the function** · Language: **Python**

## Task

The catalog maps each product code to its category. The shelf plan needs the opposite.

## Function

```python
def skus_by_category(catalog):
    ...
```

## Arguments

- **`catalog`**: a dict {sku: category}:
    - `sku` (str): product code
    - `category` (str): category

## Requirements

- Return `{category: [codes]}`.
- Categories sorted A→Z; the codes of each category sorted A→Z.

## Return

A dict of lists.

## Example (Test case 1)

```python
catalog = {'BREAD': 'fresh', 'SOAP': 'household', 'SUGAR1': 'grocery', 'SALT': 'grocery', ...}  # first 4 of 8

>>> skus_by_category(catalog)
{'drinks': ['COFFEE'],
 'fresh': ['BREAD', 'EGG10'],
 'grocery': ['FLOUR', 'NOODLE', 'SALT', 'SUGAR1'],
 'household': ['SOAP']}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
