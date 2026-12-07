# Dynamic Arrays

Classic formulas return one value per cell, so a 20-row result needs 20 formulas. A **dynamic-array** formula returns many values from one cell: the result **spills** into the cells below and to the right, and resizes when the data changes.

## 1. Spilling

![A dynamic array formula spilling](/lessons/excel-dynamic-arrays/spill.svg)

```text
A2: =SORT(UNIQUE(sales!B2:B21))
```

- Type the formula in **one** cell. The spill range gets a blue border; only A2 holds the formula.
- If a cell in the way is not empty, the result is `#SPILL!`: clear the blocking cell.
- `A2#` refers to the **whole** spill range that starts in A2, whatever its size.

## 2. The main functions

| Function | Returns |
|---|---|
| `UNIQUE(array)` | each distinct value once (first-appearance order) |
| `SORT(array, [col], [1/-1])` | a sorted copy (col = column number inside the array) |
| `SORTBY(array, by1, order1, by2, order2…)` | sorted by other ranges (that need not be shown) |
| `FILTER(array, include, [if_empty])` | rows where include is TRUE |
| `SEQUENCE(rows, [cols], [start], [step])` | a list of numbers (or dates) |
| `TAKE(array, n)` / `DROP(array, n)` | first n rows / all but the first n |
| `LET(name, value, …, result)` | names intermediate results inside a formula |
| `HSTACK(a, b…)` / `VSTACK(a, b…)` | arrays side by side / on top of each other |

## 3. FILTER conditions

`include` is an array of TRUE/FALSE with **the same rows** as the data. Combine conditions with arithmetic:

```text
=FILTER(sales!A2:D21, (sales!C2:C21="HCMC")*(sales!D2:D21>=4), "None")     AND = *
=FILTER(sales!A2:D21, (sales!C2:C21="HCMC")+(sales!C2:C21="Hue"), "None")   OR  = +
```

`AND()` / `OR()` collapse an array into one TRUE/FALSE, so they do not work here. Always give `if_empty`, otherwise an empty result is `#CALC!`.

## 4. Building reports that grow by themselves

Build the whole report in **one** formula: name the list with `LET`, compute one value per item, glue the columns with `HSTACK`.

![A report that extends itself](/lessons/excel-dynamic-arrays/growing-report.svg)

```text
A2: =LET(e, SORT(UNIQUE(sales!B2:B21)), HSTACK(e, SUMIFS(sales!E2:E21, sales!B2:B21, e)))
```

The SUMIFS criteria is an array (`e`), so it returns one total per event, in the same order as `e`.

A leaderboard sorted by the totals — sort the two columns **together**:

```text
=LET(e, UNIQUE(sales!B2:B21), t, SUMIFS(sales!E2:E21, sales!B2:B21, e), SORTBY(HSTACK(e, t), t, -1))
```

In desktop Excel you can also write a second formula next to the spill, `B2: =SUMIFS(…, A2#)`. On this site the grader computes all formulas in one pass, so a formula reading `A2#` may see an empty range: use the one-formula pattern above.

## 5. Order of operations

Nesting order matters: `TAKE(SORT(data,5,-1), 3)` is the top 3; `SORT(TAKE(data,3),5,-1)` is the first 3 rows of the sheet, sorted.

## 6. Dates with SEQUENCE

Dates are numbers, so `SEQUENCE(7, 1, start_date, 1)` lists 7 consecutive days. Pair it with `SUMIFS(…, dates, A2#)` to get a value for every day, including days without data.
