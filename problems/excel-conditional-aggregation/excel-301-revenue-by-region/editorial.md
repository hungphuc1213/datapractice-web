## Approach

1. `SUMIFS` starts with the range to add, then (criteria_range, criteria) pairs: `=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A2,sales!$J$2:$J$31,"No")`.
2. The criteria `$A2` is the label already written in column A, so one formula serves every region.
3. Fill B2 down to B5. The `$` keep the data ranges fixed while `$A2` moves to `$A3`, `$A4`…

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "B2": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A2,sales!$J$2:$J$31,\"No\")",
  "B3": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A3,sales!$J$2:$J$31,\"No\")",
  "B4": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A4,sales!$J$2:$J$31,\"No\")",
  "B5": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A5,sales!$J$2:$J$31,\"No\")"
}
```

## Common mistakes

- Adds the units column -> revenue is column H
- Uses relative ranges (sales!H2:H31) -> filled down they slide to H3:H32… and miss the first sales
- Keeps returned sales -> returned goods are not revenue

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
