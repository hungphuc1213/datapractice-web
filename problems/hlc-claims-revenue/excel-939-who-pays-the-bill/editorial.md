## Approach

1. `MIN` applies the tariff.
2. `INDEX`/`MATCH` or `XLOOKUP` finds the coverage. `IFERROR` handles patients without insurance.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=bills!A2",
  "B2": "=IF(bills!B2=\"None\",bills!C2,MIN(bills!C2,bills!D2))",
  "C2": "=ROUND(B2*IFERROR(INDEX(insurers!$B$2:$B$4,MATCH(bills!B2,insurers!$A$2:$A$4,0)),0),0)",
  "D2": "=B2-C2",
  "E2": "=bills!C2-B2",
  "F2": "=B2-bills!E2",
  "A3": "=bills!A3",
  "B3": "=IF(bills!B3=\"None\",bills!C3,MIN(bills!C3,bills!D3))",
  "C3": "=ROUND(B3*IFERROR(INDEX(insurers!$B$2:$B$4,MATCH(bills!B3,insurers!$A$2:$A$4,0)),0),0)",
  "D3": "=B3-C3",
  "E3": "=bills!C3-B3",
  "F3": "=B3-bills!E3",
  "A4": "=bills!A4",
  "B4": "=IF(bills!B4=\"None\",bills!C4,MIN(bills!C4,bills!D4))",
  "C4": "=ROUND(B4*IFERROR(INDEX(insurers!$B$2:$B$4,MATCH(bills!B4,insurers!$A$2:$A$4,0)),0),0)",
  "D4": "=B4-C4",
  "E4": "=bills!C4-B4",
  "F4": "=B4-bills!E4",
  "A5": "=bills!A5",
  "B5": "=IF(bills!B5=\"None\",bills!C5,MIN(bills!C5,bills!D5))",
  "C5": "=ROUND(B5*IFERROR(INDEX(insurers!$B$2:$B$4,MATCH(bills!B5,insurers!$A$2:$A$4,0)),0),0)",
  "D5": "=B5-C5",
  "E5": "=bills!C5-B5",
  "F5": "=B5-bills!E5",
  "A6": "=bills!A6",
  "B6": "=IF(bills!B6=\"None\",bills!C6,MIN(bills!C6,bills!D6))",
  "C6": "=ROUND(B6*IFERROR(INDEX(insurers!$B$2:$B$4,MATCH(bills!B6,insurers!$A$2:$A$4,0)),0),0)",
  "D6": "=B6-C6",
  "E6": "=bills!C6-B6",
  "F6": "=B6-bills!E6",
  "A7": "=bills!A7",
  "B7": "=IF(bills!B7=\"None\",bills!C7,MIN(bills!C7,bills!D7))",
  "C7": "=ROUND(B7*IFERROR(INDEX(insurers!$B$2:$B$4,MATCH(bills!B7,insurers!$A$2:$A$4,0)),0),0)",
  "D7": "=B7-C7",
  "E7": "=bills!C7-B7",
  "F7": "=B7-bills!E7"
}
```

## Common mistakes

- Uses the tariff even when it is higher than the charge
- Applies the coverage to the full charge and ignores the tariff
- Calculates the margin on money that never arrives

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
