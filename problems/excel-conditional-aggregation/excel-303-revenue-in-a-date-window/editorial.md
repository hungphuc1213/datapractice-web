## Approach

1. A criteria with an operator is text: `">="&settings!$A$2` builds `">=46030"` from the date in the cell.
2. Use the date column twice, once per bound: `=SUMIFS(sales!$H$2:$H$31,sales!$B$2:$B$31,">="&settings!$A$2,sales!$B$2:$B$31,"<="&settings!$B$2,sales!$J$2:$J$31,"No")`.
3. `COUNTIFS` takes the same pairs without the sum range.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=SUMIFS(sales!$H$2:$H$31,sales!$B$2:$B$31,\">=\"&settings!$A$2,sales!$B$2:$B$31,\"<=\"&settings!$B$2,sales!$J$2:$J$31,\"No\")",
  "B2": "=COUNTIFS(sales!$B$2:$B$31,\">=\"&settings!$A$2,sales!$B$2:$B$31,\"<=\"&settings!$B$2,sales!$J$2:$J$31,\"No\")"
}
```

## Common mistakes

- Uses "<"&end_date -> sales made on the last day of the window are left out
- Uses ">"&start_date -> sales made on the first day of the window are left out
- Keeps returned sales -> returned goods are not revenue

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
