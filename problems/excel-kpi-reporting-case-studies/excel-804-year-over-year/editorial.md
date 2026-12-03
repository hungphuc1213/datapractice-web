## Approach

1. Variance (absolute) and growth (relative) answer different questions: how much vs how fast.
2. `=stores!C2-stores!F2` and `=ROUND(stores!C2/stores!F2-1,4)`.
3. A blank last year makes the division fail: `=IFERROR(ROUND(stores!C2/stores!F2-1,4),"New")`.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=stores!A2",
  "B2": "=stores!C2-stores!F2",
  "C2": "=IFERROR(ROUND(stores!C2/stores!F2-1,4),\"New\")",
  "A3": "=stores!A3",
  "B3": "=stores!C3-stores!F3",
  "C3": "=IFERROR(ROUND(stores!C3/stores!F3-1,4),\"New\")",
  "A4": "=stores!A4",
  "B4": "=stores!C4-stores!F4",
  "C4": "=IFERROR(ROUND(stores!C4/stores!F4-1,4),\"New\")",
  "A5": "=stores!A5",
  "B5": "=stores!C5-stores!F5",
  "C5": "=IFERROR(ROUND(stores!C5/stores!F5-1,4),\"New\")",
  "A6": "=stores!A6",
  "B6": "=stores!C6-stores!F6",
  "C6": "=IFERROR(ROUND(stores!C6/stores!F6-1,4),\"New\")",
  "A7": "=stores!A7",
  "B7": "=stores!C7-stores!F7",
  "C7": "=IFERROR(ROUND(stores!C7/stores!F7-1,4),\"New\")",
  "A8": "=stores!A8",
  "B8": "=stores!C8-stores!F8",
  "C8": "=IFERROR(ROUND(stores!C8/stores!F8-1,4),\"New\")",
  "A9": "=stores!A9",
  "B9": "=stores!C9-stores!F9",
  "C9": "=IFERROR(ROUND(stores!C9/stores!F9-1,4),\"New\")"
}
```

## Common mistakes

- Subtracts this year from last year -> a growing store must show a positive variance
- Divides the change by this year's revenue -> growth is measured against last year
- Does not handle new stores -> a blank last year gives #DIV/0! instead of "New"

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
