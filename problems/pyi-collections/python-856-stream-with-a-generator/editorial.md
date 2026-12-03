## Approach

1. Collect values in a list; `yield` it when it is full and start a new one.
2. After the loop, yield what is left (if anything).

## Reference solution

```python
def batches(values, size):
    batch = []
    for v in values:
        batch.append(v)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch
```

## Common mistakes

- forgets the last, shorter batch
- slides by one value (windows instead of batches)

## Try it yourself

Close this tab, rewrite `run_batches` from memory, **Run** it on the sample data and **Submit**.
