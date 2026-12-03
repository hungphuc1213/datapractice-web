## Approach

1. `while balance < goal:` repeats until the goal is reached.
2. Update the balance with interest, then count the month.

## Reference solution

```python
def months_to_goal(deposit, rate, goal):
    balance = 0
    months = 0
    while balance < goal:
        balance = balance * (1 + rate) + deposit
        months += 1
    return months
```

## Common mistakes

- ignores interest: only adds the deposits
- adds interest only on the deposits of the month, not on the balance

## Try it yourself

Close this tab, rewrite `months_to_goal` from memory, **Run** it on the sample data and **Submit**.
