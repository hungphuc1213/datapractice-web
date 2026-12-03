## Approach

1. Default values are evaluated once, when the function is defined.
2. Use `booked=None` and create the list inside the function.

## Reference solution

```python
def book(seat, booked=None):
    if booked is None:
        booked = []
    booked.append(seat)
    return booked
```

## Common mistakes

- `booked=[]` is created once and shared by every call

## Try it yourself

Close this tab, rewrite `run_bookings` from memory, **Run** it on the sample data and **Submit**.
