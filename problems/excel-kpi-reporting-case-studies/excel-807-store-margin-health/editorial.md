## Approach

1. Margin answers 'how much of each dollar of sales is left'; markup answers 'how much is added on top of cost'. Same profit, different base.
2. `=ROUND((stores!C2-stores!E2)/stores!C2,4)`.
3. `=IF(B2>=settings!$A$2,"Healthy","Review")`; fill down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=stores!A2",
  "B2": "=ROUND((stores!C2-stores!E2)/stores!C2,4)",
  "C2": "=IF(B2>=settings!$A$2,\"Healthy\",\"Review\")",
  "A3": "=stores!A3",
  "B3": "=ROUND((stores!C3-stores!E3)/stores!C3,4)",
  "C3": "=IF(B3>=settings!$A$2,\"Healthy\",\"Review\")",
  "A4": "=stores!A4",
  "B4": "=ROUND((stores!C4-stores!E4)/stores!C4,4)",
  "C4": "=IF(B4>=settings!$A$2,\"Healthy\",\"Review\")",
  "A5": "=stores!A5",
  "B5": "=ROUND((stores!C5-stores!E5)/stores!C5,4)",
  "C5": "=IF(B5>=settings!$A$2,\"Healthy\",\"Review\")",
  "A6": "=stores!A6",
  "B6": "=ROUND((stores!C6-stores!E6)/stores!C6,4)",
  "C6": "=IF(B6>=settings!$A$2,\"Healthy\",\"Review\")",
  "A7": "=stores!A7",
  "B7": "=ROUND((stores!C7-stores!E7)/stores!C7,4)",
  "C7": "=IF(B7>=settings!$A$2,\"Healthy\",\"Review\")",
  "A8": "=stores!A8",
  "B8": "=ROUND((stores!C8-stores!E8)/stores!C8,4)",
  "C8": "=IF(B8>=settings!$A$2,\"Healthy\",\"Review\")",
  "A9": "=stores!A9",
  "B9": "=ROUND((stores!C9-stores!E9)/stores!C9,4)",
  "C9": "=IF(B9>=settings!$A$2,\"Healthy\",\"Review\")"
}
```

## Common mistakes

- Divides the profit by the cost -> that is the markup; the margin divides by revenue
- Writes settings!A2 without $ -> below row 2 the target is an empty cell (0) and every store looks healthy
- Uses > target -> a store exactly at the target margin is healthy

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
