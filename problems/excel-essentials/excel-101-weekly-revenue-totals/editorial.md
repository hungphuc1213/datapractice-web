## Approach

1. A formula starts with `=`. `SUM(range)` adds every number of a range: `weekly_sales!B2:B9` is column B of the `weekly_sales` sheet, rows 2 to 9 (the header in row 1 is left out).
2. Do the same for columns C and D.
3. Build the net revenue from the cells of the Answer sheet: `=A2+B2-C2`. If a total changes, the net follows.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=SUM(weekly_sales!B2:B9)",
  "B2": "=SUM(weekly_sales!C2:C9)",
  "C2": "=SUM(weekly_sales!D2:D9)",
  "D2": "=A2+B2-C2"
}
```

## Common mistakes

- Sums rows 2-8 only -> the last week (row 9) is left out
- Builds the net revenue from the online total only -> in-store sales are part of the revenue
- Adds the returns to the net revenue -> refunds must be subtracted

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
