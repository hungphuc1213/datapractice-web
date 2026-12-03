## Approach

1. `COUNTIFS(range1, criteria1, range2, criteria2)` counts rows meeting every condition: `=COUNTIFS(sales!$D$2:$D$31,$A2,sales!$J$2:$J$31,"No")`.
2. `AVERAGEIFS` has the same shape as `SUMIFS` (average range first): `=ROUND(AVERAGEIFS(sales!$H$2:$H$31,sales!$D$2:$D$31,$A2,sales!$J$2:$J$31,"No"),2)`.
3. Fill B2:C2 down to row 3.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "B2": "=COUNTIFS(sales!$D$2:$D$31,$A2,sales!$J$2:$J$31,\"No\")",
  "C2": "=ROUND(AVERAGEIFS(sales!$H$2:$H$31,sales!$D$2:$D$31,$A2,sales!$J$2:$J$31,\"No\"),2)",
  "B3": "=COUNTIFS(sales!$D$2:$D$31,$A3,sales!$J$2:$J$31,\"No\")",
  "C3": "=ROUND(AVERAGEIFS(sales!$H$2:$H$31,sales!$D$2:$D$31,$A3,sales!$J$2:$J$31,\"No\"),2)"
}
```

## Common mistakes

- Counts returned sales too -> only kept sales are orders
- Averages every sale of the sheet -> the average must be per channel (AVERAGEIFS)
- Does not round -> the average ticket is shown to the cent

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
