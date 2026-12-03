## Approach

1. `LET(e, SORT(UNIQUE(sales!B2:B21)), …)` names the sorted list once.
2. `SUMIFS(sales!E2:E21,sales!B2:B21,e)` with an array as criteria gives one total per event, in the order of `e`.
3. `HSTACK` glues the columns: `=LET(e,SORT(UNIQUE(sales!B2:B21)),HSTACK(e,SUMIFS(sales!E2:E21,sales!B2:B21,e)))` in A2 only.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=LET(e,SORT(UNIQUE(sales!B2:B21)),HSTACK(e,SUMIFS(sales!E2:E21,sales!B2:B21,e)))"
}
```

## Common mistakes

- Does not sort the events -> the report is A→Z
- Computes the totals on a second, unsorted UNIQUE list -> each total sits next to the wrong event; reuse e
- Adds the tickets -> revenue is the amount column

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
