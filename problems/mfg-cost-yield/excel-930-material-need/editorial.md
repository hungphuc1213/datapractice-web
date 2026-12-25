## Approach

1. Divide by the yield, do not add a percentage.
2. `ROUNDUP(…, 0)` gives whole pieces.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=parts!A2",
  "B2": "=ROUNDUP(ROUND(settings!$A$2*parts!B2/parts!C2,6),0)",
  "C2": "=MAX(0,B2-parts!D2)",
  "D2": "=ROUNDUP(C2/parts!E2,0)",
  "A3": "=parts!A3",
  "B3": "=ROUNDUP(ROUND(settings!$A$2*parts!B3/parts!C3,6),0)",
  "C3": "=MAX(0,B3-parts!D3)",
  "D3": "=ROUNDUP(C3/parts!E3,0)",
  "A4": "=parts!A4",
  "B4": "=ROUNDUP(ROUND(settings!$A$2*parts!B4/parts!C4,6),0)",
  "C4": "=MAX(0,B4-parts!D4)",
  "D4": "=ROUNDUP(C4/parts!E4,0)",
  "A5": "=parts!A5",
  "B5": "=ROUNDUP(ROUND(settings!$A$2*parts!B5/parts!C5,6),0)",
  "C5": "=MAX(0,B5-parts!D5)",
  "D5": "=ROUNDUP(C5/parts!E5,0)",
  "A6": "=parts!A6",
  "B6": "=ROUNDUP(ROUND(settings!$A$2*parts!B6/parts!C6,6),0)",
  "C6": "=MAX(0,B6-parts!D6)",
  "D6": "=ROUNDUP(C6/parts!E6,0)",
  "A7": "=parts!A7",
  "B7": "=ROUNDUP(ROUND(settings!$A$2*parts!B7/parts!C7,6),0)",
  "C7": "=MAX(0,B7-parts!D7)",
  "D7": "=ROUNDUP(C7/parts!E7,0)"
}
```

## Common mistakes

- Adds the loss as a percentage -> a few pieces are missing at the end
- Forgets MAX -> a full warehouse leads to a negative order
- Rounds the packs to the nearest number -> sometimes one pack too few

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
