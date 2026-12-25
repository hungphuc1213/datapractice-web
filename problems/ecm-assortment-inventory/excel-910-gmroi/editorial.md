## Approach

1. Same numerator, two denominators.
2. Lock the target with `$A$2`.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=categories!A2",
  "B2": "=ROUND((categories!B2-categories!C2)/categories!B2,4)",
  "C2": "=ROUND((categories!B2-categories!C2)/categories!D2,2)",
  "D2": "=IF(C2>=settings!$A$2,\"Grow\",\"Review\")",
  "A3": "=categories!A3",
  "B3": "=ROUND((categories!B3-categories!C3)/categories!B3,4)",
  "C3": "=ROUND((categories!B3-categories!C3)/categories!D3,2)",
  "D3": "=IF(C3>=settings!$A$2,\"Grow\",\"Review\")",
  "A4": "=categories!A4",
  "B4": "=ROUND((categories!B4-categories!C4)/categories!B4,4)",
  "C4": "=ROUND((categories!B4-categories!C4)/categories!D4,2)",
  "D4": "=IF(C4>=settings!$A$2,\"Grow\",\"Review\")",
  "A5": "=categories!A5",
  "B5": "=ROUND((categories!B5-categories!C5)/categories!B5,4)",
  "C5": "=ROUND((categories!B5-categories!C5)/categories!D5,2)",
  "D5": "=IF(C5>=settings!$A$2,\"Grow\",\"Review\")",
  "A6": "=categories!A6",
  "B6": "=ROUND((categories!B6-categories!C6)/categories!B6,4)",
  "C6": "=ROUND((categories!B6-categories!C6)/categories!D6,2)",
  "D6": "=IF(C6>=settings!$A$2,\"Grow\",\"Review\")",
  "A7": "=categories!A7",
  "B7": "=ROUND((categories!B7-categories!C7)/categories!B7,4)",
  "C7": "=ROUND((categories!B7-categories!C7)/categories!D7,2)",
  "D7": "=IF(C7>=settings!$A$2,\"Grow\",\"Review\")",
  "A8": "=categories!A8",
  "B8": "=ROUND((categories!B8-categories!C8)/categories!B8,4)",
  "C8": "=ROUND((categories!B8-categories!C8)/categories!D8,2)",
  "D8": "=IF(C8>=settings!$A$2,\"Grow\",\"Review\")"
}
```

## Common mistakes

- Divides by the cost -> that is a markup, always higher than the margin
- Uses sales instead of gross margin -> selling at cost would look profitable
- Forgets the $ signs -> from row 3 the target is an empty cell

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
