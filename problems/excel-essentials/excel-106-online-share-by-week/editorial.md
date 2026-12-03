## Approach

1. `B2`: `=ROUND(weekly_sales!B2/SUM(weekly_sales!$B$2:$B$9),4)`.
2. `weekly_sales!B2` stays relative (it must follow the row), the total range is absolute.
3. Fill down; the 8 shares add up to 1 (100%), give or take the rounding.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=weekly_sales!A2",
  "B2": "=ROUND(weekly_sales!B2/SUM(weekly_sales!$B$2:$B$9),4)",
  "A3": "=weekly_sales!A3",
  "B3": "=ROUND(weekly_sales!B3/SUM(weekly_sales!$B$2:$B$9),4)",
  "A4": "=weekly_sales!A4",
  "B4": "=ROUND(weekly_sales!B4/SUM(weekly_sales!$B$2:$B$9),4)",
  "A5": "=weekly_sales!A5",
  "B5": "=ROUND(weekly_sales!B5/SUM(weekly_sales!$B$2:$B$9),4)",
  "A6": "=weekly_sales!A6",
  "B6": "=ROUND(weekly_sales!B6/SUM(weekly_sales!$B$2:$B$9),4)",
  "A7": "=weekly_sales!A7",
  "B7": "=ROUND(weekly_sales!B7/SUM(weekly_sales!$B$2:$B$9),4)",
  "A8": "=weekly_sales!A8",
  "B8": "=ROUND(weekly_sales!B8/SUM(weekly_sales!$B$2:$B$9),4)",
  "A9": "=weekly_sales!A9",
  "B9": "=ROUND(weekly_sales!B9/SUM(weekly_sales!$B$2:$B$9),4)"
}
```

## Common mistakes

- Divides by the online + in-store total -> the task asks for the share of online revenue only
- Forgets the $ on the total range -> SUM(B2:B9) slides to B3:B10, B4:B11... and the shares do not add up to 100%
- Multiplies by 100 -> keep the decimal (0.1234); the % format is only how the cell is displayed

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
