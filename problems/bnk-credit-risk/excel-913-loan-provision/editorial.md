## Approach

1. `VLOOKUP(…, TRUE)` finds the last value that is not above yours. The table must be sorted.
2. Lock the table with `$`.
3. `MAX(0, …)` sets the floor.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=loans!A2",
  "B2": "=VLOOKUP(loans!C2,rates!$A$2:$C$6,2,TRUE)",
  "C2": "=MAX(0,loans!B2-loans!D2)",
  "D2": "=ROUND(C2*VLOOKUP(loans!C2,rates!$A$2:$C$6,3,TRUE),1)",
  "A3": "=loans!A3",
  "B3": "=VLOOKUP(loans!C3,rates!$A$2:$C$6,2,TRUE)",
  "C3": "=MAX(0,loans!B3-loans!D3)",
  "D3": "=ROUND(C3*VLOOKUP(loans!C3,rates!$A$2:$C$6,3,TRUE),1)",
  "A4": "=loans!A4",
  "B4": "=VLOOKUP(loans!C4,rates!$A$2:$C$6,2,TRUE)",
  "C4": "=MAX(0,loans!B4-loans!D4)",
  "D4": "=ROUND(C4*VLOOKUP(loans!C4,rates!$A$2:$C$6,3,TRUE),1)",
  "A5": "=loans!A5",
  "B5": "=VLOOKUP(loans!C5,rates!$A$2:$C$6,2,TRUE)",
  "C5": "=MAX(0,loans!B5-loans!D5)",
  "D5": "=ROUND(C5*VLOOKUP(loans!C5,rates!$A$2:$C$6,3,TRUE),1)",
  "A6": "=loans!A6",
  "B6": "=VLOOKUP(loans!C6,rates!$A$2:$C$6,2,TRUE)",
  "C6": "=MAX(0,loans!B6-loans!D6)",
  "D6": "=ROUND(C6*VLOOKUP(loans!C6,rates!$A$2:$C$6,3,TRUE),1)",
  "A7": "=loans!A7",
  "B7": "=VLOOKUP(loans!C7,rates!$A$2:$C$6,2,TRUE)",
  "C7": "=MAX(0,loans!B7-loans!D7)",
  "D7": "=ROUND(C7*VLOOKUP(loans!C7,rates!$A$2:$C$6,3,TRUE),1)",
  "A8": "=loans!A8",
  "B8": "=VLOOKUP(loans!C8,rates!$A$2:$C$6,2,TRUE)",
  "C8": "=MAX(0,loans!B8-loans!D8)",
  "D8": "=ROUND(C8*VLOOKUP(loans!C8,rates!$A$2:$C$6,3,TRUE),1)",
  "A9": "=loans!A9",
  "B9": "=VLOOKUP(loans!C9,rates!$A$2:$C$6,2,TRUE)",
  "C9": "=MAX(0,loans!B9-loans!D9)",
  "D9": "=ROUND(C9*VLOOKUP(loans!C9,rates!$A$2:$C$6,3,TRUE),1)",
  "A10": "=loans!A10",
  "B10": "=VLOOKUP(loans!C10,rates!$A$2:$C$6,2,TRUE)",
  "C10": "=MAX(0,loans!B10-loans!D10)",
  "D10": "=ROUND(C10*VLOOKUP(loans!C10,rates!$A$2:$C$6,3,TRUE),1)"
}
```

## Common mistakes

- Moves the border by one day -> a loan exactly on the first day stays in the better group
- Provides for the whole balance
- Has no floor -> an over-secured loan gives a negative provision

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
