## Approach

1. `INDEX` + `MATCH` finds the midpoint.
2. First the rating, then the position: nested `IF`.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=employees!A2",
  "B2": "=ROUND(employees!C2/INDEX(ranges!$C$2:$C$4,MATCH(employees!B2,ranges!$A$2:$A$4,0)),2)",
  "C2": "=IF(employees!D2=\"Weak\",0,IF(employees!D2=\"Strong\",IF(B2<0.9,0.1,IF(B2<=1.1,0.07,0.04)),IF(B2<0.9,0.07,IF(B2<=1.1,0.04,0.02))))",
  "D2": "=ROUND(employees!C2*(1+C2),2)",
  "A3": "=employees!A3",
  "B3": "=ROUND(employees!C3/INDEX(ranges!$C$2:$C$4,MATCH(employees!B3,ranges!$A$2:$A$4,0)),2)",
  "C3": "=IF(employees!D3=\"Weak\",0,IF(employees!D3=\"Strong\",IF(B3<0.9,0.1,IF(B3<=1.1,0.07,0.04)),IF(B3<0.9,0.07,IF(B3<=1.1,0.04,0.02))))",
  "D3": "=ROUND(employees!C3*(1+C3),2)",
  "A4": "=employees!A4",
  "B4": "=ROUND(employees!C4/INDEX(ranges!$C$2:$C$4,MATCH(employees!B4,ranges!$A$2:$A$4,0)),2)",
  "C4": "=IF(employees!D4=\"Weak\",0,IF(employees!D4=\"Strong\",IF(B4<0.9,0.1,IF(B4<=1.1,0.07,0.04)),IF(B4<0.9,0.07,IF(B4<=1.1,0.04,0.02))))",
  "D4": "=ROUND(employees!C4*(1+C4),2)",
  "A5": "=employees!A5",
  "B5": "=ROUND(employees!C5/INDEX(ranges!$C$2:$C$4,MATCH(employees!B5,ranges!$A$2:$A$4,0)),2)",
  "C5": "=IF(employees!D5=\"Weak\",0,IF(employees!D5=\"Strong\",IF(B5<0.9,0.1,IF(B5<=1.1,0.07,0.04)),IF(B5<0.9,0.07,IF(B5<=1.1,0.04,0.02))))",
  "D5": "=ROUND(employees!C5*(1+C5),2)",
  "A6": "=employees!A6",
  "B6": "=ROUND(employees!C6/INDEX(ranges!$C$2:$C$4,MATCH(employees!B6,ranges!$A$2:$A$4,0)),2)",
  "C6": "=IF(employees!D6=\"Weak\",0,IF(employees!D6=\"Strong\",IF(B6<0.9,0.1,IF(B6<=1.1,0.07,0.04)),IF(B6<0.9,0.07,IF(B6<=1.1,0.04,0.02))))",
  "D6": "=ROUND(employees!C6*(1+C6),2)",
  "A7": "=employees!A7",
  "B7": "=ROUND(employees!C7/INDEX(ranges!$C$2:$C$4,MATCH(employees!B7,ranges!$A$2:$A$4,0)),2)",
  "C7": "=IF(employees!D7=\"Weak\",0,IF(employees!D7=\"Strong\",IF(B7<0.9,0.1,IF(B7<=1.1,0.07,0.04)),IF(B7<0.9,0.07,IF(B7<=1.1,0.04,0.02))))",
  "D7": "=ROUND(employees!C7*(1+C7),2)",
  "A8": "=employees!A8",
  "B8": "=ROUND(employees!C8/INDEX(ranges!$C$2:$C$4,MATCH(employees!B8,ranges!$A$2:$A$4,0)),2)",
  "C8": "=IF(employees!D8=\"Weak\",0,IF(employees!D8=\"Strong\",IF(B8<0.9,0.1,IF(B8<=1.1,0.07,0.04)),IF(B8<0.9,0.07,IF(B8<=1.1,0.04,0.02))))",
  "D8": "=ROUND(employees!C8*(1+C8),2)",
  "A9": "=employees!A9",
  "B9": "=ROUND(employees!C9/INDEX(ranges!$C$2:$C$4,MATCH(employees!B9,ranges!$A$2:$A$4,0)),2)",
  "C9": "=IF(employees!D9=\"Weak\",0,IF(employees!D9=\"Strong\",IF(B9<0.9,0.1,IF(B9<=1.1,0.07,0.04)),IF(B9<0.9,0.07,IF(B9<=1.1,0.04,0.02))))",
  "D9": "=ROUND(employees!C9*(1+C9),2)",
  "A10": "=employees!A10",
  "B10": "=ROUND(employees!C10/INDEX(ranges!$C$2:$C$4,MATCH(employees!B10,ranges!$A$2:$A$4,0)),2)",
  "C10": "=IF(employees!D10=\"Weak\",0,IF(employees!D10=\"Strong\",IF(B10<0.9,0.1,IF(B10<=1.1,0.07,0.04)),IF(B10<0.9,0.07,IF(B10<=1.1,0.04,0.02))))",
  "D10": "=ROUND(employees!C10*(1+C10),2)"
}
```

## Common mistakes

- Divides by the maximum instead of the midpoint -> everybody looks underpaid
- Looks only at the rating -> people far below the range never catch up
- Adds the percentage to the salary -> 0.07 million instead of 7%

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
