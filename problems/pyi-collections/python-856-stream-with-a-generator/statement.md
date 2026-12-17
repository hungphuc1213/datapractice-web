# Process a Stream With a Generator

> Topic: **The collections Module** · Difficulty: **hard** · Exercise: **Write the function** · Language: **Python**

## Task

Logs are too big to load at once. Write a **generator** `batches(values, size)` that yields consecutive lists of at most `size` values.

## Function

```python
def batches(values, size):
    ...
    yield batch
```

The grader runs your code through a small driver `run_batches(values, size)` on the data below and compares what it collects.

## Arguments

- **`values`**: a list of values (int): watch minutes of one session
- **`size`**: a single value (int): batch size

## Requirements

- `list(batches([1, 2, 3, 4, 5], 2))` → `[[1, 2], [3, 4], [5]]`.
- Use `yield` (required).
- The grader consumes your generator and records `(batch_size, batch_total)` for each batch.

## Return

Grader result: a list of `(len, sum)` tuples.

## Example (Test case 1)

```python
values = [63, 102, 73, 99, ...]  # first 4 of 26
size = 10

>>> run_batches(values, size)
[(10, 606), (10, 543), (6, 406)]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
