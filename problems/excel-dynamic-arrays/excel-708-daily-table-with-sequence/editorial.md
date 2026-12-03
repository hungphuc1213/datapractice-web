## Approach

1. `SEQUENCE(rows, columns, start, step)` generates numbers; dates are numbers, so it generates days.
2. `LET(d, SEQUENCE(settings!$E$2,1,settings!$D$2,1), …)` names the list of days.
3. `=LET(d,SEQUENCE(settings!$E$2,1,settings!$D$2,1),HSTACK(d,SUMIFS(sales!E2:E21,sales!F2:F21,d)))` in A2: one revenue per day (0 when there was no order).

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=LET(d,SEQUENCE(settings!$E$2,1,settings!$D$2,1),HSTACK(d,SUMIFS(sales!E2:E21,sales!F2:F21,d)))"
}
```

## Common mistakes

- Uses SEQUENCE(days) -> it counts 1, 2, 3…; start at the date in settings!D2
- Types 7 days -> the number of days is settings!E2 and changes between tests
- Counts the orders (COUNTIFS) -> the table shows revenue, the sum of amount

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
