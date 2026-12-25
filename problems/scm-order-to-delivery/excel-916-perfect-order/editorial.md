## Approach

1. Multiply the four ratios.
2. `MATCH(MIN(…), …, 0)` gives the position, `INDEX` on row 1 gives the name.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=hubs!A2",
  "B2": "=ROUND(hubs!C2/hubs!B2*hubs!D2/hubs!B2*hubs!E2/hubs!B2*hubs!F2/hubs!B2,4)",
  "C2": "=ROUND(hubs!B2*B2,0)",
  "D2": "=INDEX(hubs!$C$1:$F$1,MATCH(MIN(hubs!C2:F2),hubs!C2:F2,0))",
  "A3": "=hubs!A3",
  "B3": "=ROUND(hubs!C3/hubs!B3*hubs!D3/hubs!B3*hubs!E3/hubs!B3*hubs!F3/hubs!B3,4)",
  "C3": "=ROUND(hubs!B3*B3,0)",
  "D3": "=INDEX(hubs!$C$1:$F$1,MATCH(MIN(hubs!C3:F3),hubs!C3:F3,0))",
  "A4": "=hubs!A4",
  "B4": "=ROUND(hubs!C4/hubs!B4*hubs!D4/hubs!B4*hubs!E4/hubs!B4*hubs!F4/hubs!B4,4)",
  "C4": "=ROUND(hubs!B4*B4,0)",
  "D4": "=INDEX(hubs!$C$1:$F$1,MATCH(MIN(hubs!C4:F4),hubs!C4:F4,0))",
  "A5": "=hubs!A5",
  "B5": "=ROUND(hubs!C5/hubs!B5*hubs!D5/hubs!B5*hubs!E5/hubs!B5*hubs!F5/hubs!B5,4)",
  "C5": "=ROUND(hubs!B5*B5,0)",
  "D5": "=INDEX(hubs!$C$1:$F$1,MATCH(MIN(hubs!C5:F5),hubs!C5:F5,0))",
  "A6": "=hubs!A6",
  "B6": "=ROUND(hubs!C6/hubs!B6*hubs!D6/hubs!B6*hubs!E6/hubs!B6*hubs!F6/hubs!B6,4)",
  "C6": "=ROUND(hubs!B6*B6,0)",
  "D6": "=INDEX(hubs!$C$1:$F$1,MATCH(MIN(hubs!C6:F6),hubs!C6:F6,0))",
  "A7": "=hubs!A7",
  "B7": "=ROUND(hubs!C7/hubs!B7*hubs!D7/hubs!B7*hubs!E7/hubs!B7*hubs!F7/hubs!B7,4)",
  "C7": "=ROUND(hubs!B7*B7,0)",
  "D7": "=INDEX(hubs!$C$1:$F$1,MATCH(MIN(hubs!C7:F7),hubs!C7:F7,0))"
}
```

## Common mistakes

- Averages the four rates -> four steps at 95% look like 95%, but only 81% of the orders are perfect
- Takes the smallest step as the number of perfect orders -> the other steps fail on other orders
- Finds the best step instead of the weakest

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
