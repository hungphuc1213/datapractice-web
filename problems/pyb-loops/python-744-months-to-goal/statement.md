# Months to Reach a Savings Goal

> Topic: **Loops** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

A barista saves to open her own kiosk. How many months until the balance reaches the goal?

## Function

```python
def months_to_goal(deposit, rate, goal):
    ...
```

## Arguments

- **`deposit`**: a single value (int): amount saved at the end of each month (VND)
- **`rate`**: a single value (float): monthly interest rate, e.g. 0.005
- **`goal`**: a single value (int): savings goal (VND)

## Requirements

- Start at balance 0.
- Each month: `balance = balance * (1 + rate) + deposit`.
- Return the first month when `balance >= goal`. A `while` loop fits best here (any approach with the right result is accepted).

## Return

An `int`: the number of months.

## Example (Test case 1)

```python
deposit = 3000000
rate = 0.006
goal = 132000000

>>> months_to_goal(deposit, rate, goal)
40
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
