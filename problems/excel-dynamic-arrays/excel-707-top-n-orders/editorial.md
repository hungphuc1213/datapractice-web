## Approach

1. `TAKE(array, rows)` keeps the first n rows of an array (negative n = the last rows).
2. Functions nest: the inner `SORT` runs first, `TAKE` cuts its result.
3. `=TAKE(SORT(sales!A2:E21,5,-1),settings!$C$2)` in A2.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=TAKE(SORT(sales!A2:E21,5,-1),settings!$C$2)"
}
```

## Common mistakes

- Sorts ascending -> TAKE then returns the smallest orders
- Types 3 -> the number of orders to show is settings!C2 and changes between tests
- Takes the first rows before sorting -> those are the first orders of the sheet, not the biggest

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
