## Approach

1. The four costs sit side by side: `SUM(channels!D2:G2)`.
2. Same numerator, two denominators: orders, then net revenue.
3. Lock the target with `settings!$A$2` before filling down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=channels!A2",
  "B2": "=ROUND((channels!C2-SUM(channels!D2:G2))/channels!B2,2)",
  "C2": "=ROUND((channels!C2-SUM(channels!D2:G2))/channels!C2,4)",
  "D2": "=IF(B2<0,\"Losing\",IF(C2>=settings!$A$2,\"Healthy\",\"Thin\"))",
  "A3": "=channels!A3",
  "B3": "=ROUND((channels!C3-SUM(channels!D3:G3))/channels!B3,2)",
  "C3": "=ROUND((channels!C3-SUM(channels!D3:G3))/channels!C3,4)",
  "D3": "=IF(B3<0,\"Losing\",IF(C3>=settings!$A$2,\"Healthy\",\"Thin\"))",
  "A4": "=channels!A4",
  "B4": "=ROUND((channels!C4-SUM(channels!D4:G4))/channels!B4,2)",
  "C4": "=ROUND((channels!C4-SUM(channels!D4:G4))/channels!C4,4)",
  "D4": "=IF(B4<0,\"Losing\",IF(C4>=settings!$A$2,\"Healthy\",\"Thin\"))",
  "A5": "=channels!A5",
  "B5": "=ROUND((channels!C5-SUM(channels!D5:G5))/channels!B5,2)",
  "C5": "=ROUND((channels!C5-SUM(channels!D5:G5))/channels!C5,4)",
  "D5": "=IF(B5<0,\"Losing\",IF(C5>=settings!$A$2,\"Healthy\",\"Thin\"))",
  "A6": "=channels!A6",
  "B6": "=ROUND((channels!C6-SUM(channels!D6:G6))/channels!B6,2)",
  "C6": "=ROUND((channels!C6-SUM(channels!D6:G6))/channels!C6,4)",
  "D6": "=IF(B6<0,\"Losing\",IF(C6>=settings!$A$2,\"Healthy\",\"Thin\"))",
  "A7": "=channels!A7",
  "B7": "=ROUND((channels!C7-SUM(channels!D7:G7))/channels!B7,2)",
  "C7": "=ROUND((channels!C7-SUM(channels!D7:G7))/channels!C7,4)",
  "D7": "=IF(B7<0,\"Losing\",IF(C7>=settings!$A$2,\"Healthy\",\"Thin\"))"
}
```

## Common mistakes

- Leaves marketing out -> the variable cost of winning the order is missing
- Divides by the cost of goods -> that is a markup; a margin is measured on revenue
- Uses settings!A2 without $ -> filled down, the target becomes an empty cell and thin channels look healthy

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
