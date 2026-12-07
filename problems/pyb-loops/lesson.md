# Loops

A loop repeats the same steps for every item: every day of sales, every order, every customer. Most analyst code is "loop over the data, and keep track of something".

## 1. for loops

```python
sales = [1200000, 950000, 1430000]
for s in sales:
    print(s)
```

`s` takes each value in turn. The indented block runs once per item.

- `range(n)` gives 0, 1, ..., n-1; `range(a, b)` gives a, ..., b-1.
- `enumerate(items)` gives `(position, item)` pairs; `enumerate(items, start=1)` numbers from 1, handy for "day 1, day 2...".

```python
for day, s in enumerate(sales, start=1):
    print(day, s)
```

## 2. The accumulator pattern

Create the result **before** the loop, update it **inside**, use it **after**:

![Tracing an accumulator loop](/lessons/pyb-loops/accumulator.svg)

```python
total = 0                 # before
for s in sales:
    total += s            # inside
average = total / len(sales)   # after
```

Same idea for counting (`count += 1` under a condition), for the best value so far, and for building a list (`result.append(...)`). A classic bug is putting `total = 0` inside the loop: it resets every time and only the last item survives.

## 3. Finding the best item

```python
best_i, best_v = 0, sales[0]
for i, v in enumerate(sales):
    if v > best_v:            # > keeps the FIRST best, >= the LAST
        best_i, best_v = i, v
```

## 4. while loops

`while` repeats as long as a condition is true; use it when you do not know the number of steps in advance:

![A while loop as a flowchart](/lessons/pyb-loops/while-loop.svg)

```python
balance, months = 0, 0
while balance < goal:
    balance = balance * (1 + rate) + deposit
    months += 1
```

Make sure the loop changes something that eventually makes the condition false, otherwise it never ends (the grader stops it with a time limit).

## 5. break, continue and early return

- `break` leaves the loop immediately; `continue` skips to the next item.
- Inside a function, `return` inside the loop stops everything: perfect for "the first day below target".

```python
def first_below(sales, target):
    for day, s in enumerate(sales, start=1):
        if s < target:
            return day
    return -1          # reached only if no day matched
```

## 6. Loops over slices and nested loops

`sales[w*7 : w*7 + 7]` is week `w` (0-based). Loop over weeks with `range(4)`, and over the days of each week inside: a **nested** loop. Off-by-one mistakes (`+ 6` instead of `+ 7`) are the most common bug here.

## Key takeaways

- `for item in items` for each item; `enumerate` when you also need the position.
- Accumulators: initialise before the loop, update inside.
- `while` for "until a condition is reached"; always move towards the stop condition.
- `return` / `break` to stop early; check boundaries and off-by-one errors.
