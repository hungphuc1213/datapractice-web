## Approach

1. All four answers use the same range `weekly_sales!B2:B9`.
2. `AVERAGE`, `MAX`, `MIN` and `COUNT` ignore blank cells, which is exactly what the owner wants here.
3. `COUNTA` counts any non-empty cell (text too), so it would also count the header if the range started at row 1.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=ROUND(AVERAGE(weekly_sales!B2:B9),2)",
  "B2": "=MAX(weekly_sales!B2:B9)",
  "C2": "=MIN(weekly_sales!B2:B9)",
  "D2": "=COUNT(weekly_sales!B2:B9)"
}
```

## Common mistakes

- Divides the total by 8 -> closed weeks (blank cells) drag the average down; AVERAGE skips blanks
- Uses rows 2-8 for MAX / MIN -> the last week (row 9) is ignored
- Counts with COUNTA from row 1 -> the header is counted as a week

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
