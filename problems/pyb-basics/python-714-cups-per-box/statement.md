# Carry Boxes Needed for an Order

> Topic: **Python Basics: Variables, Types & Operators** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

A company orders many drinks. Staff pack them into carry boxes of the same size.

## Function

```python
def pack_cups(cups, box_size):
    ...
```

## Arguments

- **`cups`**: a single value (int): number of cups in a big order
- **`box_size`**: a single value (int): cups that fit in one carry box

## Requirements

- Return the number of **full** boxes and the cups left over.
- Use `//` (whole division) and `%` (remainder).

## Return

A tuple `(full_boxes, cups_left)`, two ints.

## Example (Test case 1)

```python
cups = 114
box_size = 4

>>> pack_cups(cups, box_size)
(28, 2)
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
