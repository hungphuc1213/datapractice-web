## Approach

1. `UNIQUE(sales!B2:B21)` is the list; `SUMIFS(sales!E2:E21,sales!B2:B21,UNIQUE(sales!B2:B21))` is the total of each item of that list, in the same order.
2. `LET(e, …, t, …)` names the list and its totals; `HSTACK(e, t)` builds the 2-column table.
3. A2: `=LET(e,UNIQUE(sales!B2:B21),t,SUMIFS(sales!E2:E21,sales!B2:B21,e),SORTBY(HSTACK(e,t),t,-1))` sorts the whole table by the totals.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=LET(e,UNIQUE(sales!B2:B21),t,SUMIFS(sales!E2:E21,sales!B2:B21,e),SORTBY(HSTACK(e,t),t,-1))"
}
```

## Common mistakes

- Uses the raw event column instead of UNIQUE -> each event appears once per order
- Sorts A→Z -> a leaderboard is sorted by total revenue, highest first
- Sorts the events but not the totals -> each total sits next to the wrong event; sort the two columns together

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
