## Approach

1. `B2`: `=SUM(weekly_sales!$B$2:B2)`. The start `$B$2` is absolute, the end `B2` is relative.
2. Filled down to row 3 the formula becomes `SUM(weekly_sales!$B$2:B3)`: the range grows by one week per row.
3. Check: the last row must equal `SUM` of the whole column.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=weekly_sales!A2",
  "B2": "=SUM(weekly_sales!$B$2:B2)",
  "A3": "=weekly_sales!A3",
  "B3": "=SUM(weekly_sales!$B$2:B3)",
  "A4": "=weekly_sales!A4",
  "B4": "=SUM(weekly_sales!$B$2:B4)",
  "A5": "=weekly_sales!A5",
  "B5": "=SUM(weekly_sales!$B$2:B5)",
  "A6": "=weekly_sales!A6",
  "B6": "=SUM(weekly_sales!$B$2:B6)",
  "A7": "=weekly_sales!A7",
  "B7": "=SUM(weekly_sales!$B$2:B7)",
  "A8": "=weekly_sales!A8",
  "B8": "=SUM(weekly_sales!$B$2:B8)",
  "A9": "=weekly_sales!A9",
  "B9": "=SUM(weekly_sales!$B$2:B9)"
}
```

## Common mistakes

- Anchors both ends ($B$2:$B$9) -> every row shows the quarter total
- Does not anchor the start (B2:B2) -> after filling down each row sums only its own week
- Sums up to the previous row ($B$1:B1) -> each week misses its own revenue and week 1 shows 0

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
