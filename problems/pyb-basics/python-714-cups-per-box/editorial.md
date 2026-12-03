## Approach

1. `cups // box_size` gives the full boxes.
2. `cups % box_size` gives the remainder.
3. Return both in a tuple, in that order.

## Reference solution

```python
def pack_cups(cups, box_size):
    full_boxes = cups // box_size
    cups_left = cups % box_size
    return (full_boxes, cups_left)
```

## Common mistakes

- uses / instead of //: 12.5 boxes is not a number of full boxes
- returns the two numbers in the wrong order

## Try it yourself

Close this tab, rewrite `pack_cups` from memory, **Run** it on the sample data and **Submit**.
