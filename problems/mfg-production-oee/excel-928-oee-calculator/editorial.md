## Approach

1. `MIN` finds the smallest value, `MATCH` its place.
2. Check: good units × ideal cycle ÷ planned time.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=shifts!A2",
  "B2": "=ROUND((shifts!B2-shifts!C2-shifts!D2)/(shifts!B2-shifts!C2),4)",
  "C2": "=ROUND(shifts!E2*shifts!F2/(shifts!B2-shifts!C2-shifts!D2),4)",
  "D2": "=ROUND((shifts!F2-shifts!G2)/shifts!F2,4)",
  "E2": "=ROUND(B2*C2*D2,3)",
  "F2": "=INDEX({\"Availability\",\"Performance\",\"Quality\"},MATCH(MIN(B2:D2),B2:D2,0))",
  "A3": "=shifts!A3",
  "B3": "=ROUND((shifts!B3-shifts!C3-shifts!D3)/(shifts!B3-shifts!C3),4)",
  "C3": "=ROUND(shifts!E3*shifts!F3/(shifts!B3-shifts!C3-shifts!D3),4)",
  "D3": "=ROUND((shifts!F3-shifts!G3)/shifts!F3,4)",
  "E3": "=ROUND(B3*C3*D3,3)",
  "F3": "=INDEX({\"Availability\",\"Performance\",\"Quality\"},MATCH(MIN(B3:D3),B3:D3,0))",
  "A4": "=shifts!A4",
  "B4": "=ROUND((shifts!B4-shifts!C4-shifts!D4)/(shifts!B4-shifts!C4),4)",
  "C4": "=ROUND(shifts!E4*shifts!F4/(shifts!B4-shifts!C4-shifts!D4),4)",
  "D4": "=ROUND((shifts!F4-shifts!G4)/shifts!F4,4)",
  "E4": "=ROUND(B4*C4*D4,3)",
  "F4": "=INDEX({\"Availability\",\"Performance\",\"Quality\"},MATCH(MIN(B4:D4),B4:D4,0))",
  "A5": "=shifts!A5",
  "B5": "=ROUND((shifts!B5-shifts!C5-shifts!D5)/(shifts!B5-shifts!C5),4)",
  "C5": "=ROUND(shifts!E5*shifts!F5/(shifts!B5-shifts!C5-shifts!D5),4)",
  "D5": "=ROUND((shifts!F5-shifts!G5)/shifts!F5,4)",
  "E5": "=ROUND(B5*C5*D5,3)",
  "F5": "=INDEX({\"Availability\",\"Performance\",\"Quality\"},MATCH(MIN(B5:D5),B5:D5,0))",
  "A6": "=shifts!A6",
  "B6": "=ROUND((shifts!B6-shifts!C6-shifts!D6)/(shifts!B6-shifts!C6),4)",
  "C6": "=ROUND(shifts!E6*shifts!F6/(shifts!B6-shifts!C6-shifts!D6),4)",
  "D6": "=ROUND((shifts!F6-shifts!G6)/shifts!F6,4)",
  "E6": "=ROUND(B6*C6*D6,3)",
  "F6": "=INDEX({\"Availability\",\"Performance\",\"Quality\"},MATCH(MIN(B6:D6),B6:D6,0))",
  "A7": "=shifts!A7",
  "B7": "=ROUND((shifts!B7-shifts!C7-shifts!D7)/(shifts!B7-shifts!C7),4)",
  "C7": "=ROUND(shifts!E7*shifts!F7/(shifts!B7-shifts!C7-shifts!D7),4)",
  "D7": "=ROUND((shifts!F7-shifts!G7)/shifts!F7,4)",
  "E7": "=ROUND(B7*C7*D7,3)",
  "F7": "=INDEX({\"Availability\",\"Performance\",\"Quality\"},MATCH(MIN(B7:D7),B7:D7,0))"
}
```

## Common mistakes

- Divides by the whole shift -> lunch counts as a loss
- Divides units by minutes -> only correct when the ideal cycle is 1
- Averages the three factors -> OEE is much too high

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
