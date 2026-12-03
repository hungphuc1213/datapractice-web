## Approach

1. Dates are numbers in Excel, so a month is a range of numbers: from the 1st to the last day.
2. `EOMONTH(date, 0)` returns the last day of that date's month (28, 30 or 31 handled for you).
3. `=SUMIFS(sales!$H$2:$H$31,sales!$B$2:$B$31,">="&$A2,sales!$B$2:$B$31,"<="&EOMONTH($A2,0),sales!$J$2:$J$31,"No")`, then the same pairs in COUNTIFS; fill down to row 4.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "B2": "=SUMIFS(sales!$H$2:$H$31,sales!$B$2:$B$31,\">=\"&$A2,sales!$B$2:$B$31,\"<=\"&EOMONTH($A2,0),sales!$J$2:$J$31,\"No\")",
  "C2": "=COUNTIFS(sales!$B$2:$B$31,\">=\"&$A2,sales!$B$2:$B$31,\"<=\"&EOMONTH($A2,0),sales!$J$2:$J$31,\"No\")",
  "B3": "=SUMIFS(sales!$H$2:$H$31,sales!$B$2:$B$31,\">=\"&$A3,sales!$B$2:$B$31,\"<=\"&EOMONTH($A3,0),sales!$J$2:$J$31,\"No\")",
  "C3": "=COUNTIFS(sales!$B$2:$B$31,\">=\"&$A3,sales!$B$2:$B$31,\"<=\"&EOMONTH($A3,0),sales!$J$2:$J$31,\"No\")",
  "B4": "=SUMIFS(sales!$H$2:$H$31,sales!$B$2:$B$31,\">=\"&$A4,sales!$B$2:$B$31,\"<=\"&EOMONTH($A4,0),sales!$J$2:$J$31,\"No\")",
  "C4": "=COUNTIFS(sales!$B$2:$B$31,\">=\"&$A4,sales!$B$2:$B$31,\"<=\"&EOMONTH($A4,0),sales!$J$2:$J$31,\"No\")"
}
```

## Common mistakes

- Uses ">"&$A2 -> sales made on the 1st of the month are left out
- Uses "<"&EOMONTH(...) -> sales made on the last day of the month are left out
- Keeps returned sales -> returned goods are not revenue

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
