## Approach

1. In row 2 (April): `AVERAGE(demand!B2:B4)`; the range slides down when you fill.
2. The actual of April is in `demand!B5`, three rows below.
3. `ABS` removes the sign for the percentage.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=demand!A5",
  "B2": "=ROUND(AVERAGE(demand!B2:B4),1)",
  "C2": "=ROUND(B2-demand!B5,1)",
  "D2": "=ROUND(ABS(C2)/demand!B5,4)",
  "A3": "=demand!A6",
  "B3": "=ROUND(AVERAGE(demand!B3:B5),1)",
  "C3": "=ROUND(B3-demand!B6,1)",
  "D3": "=ROUND(ABS(C3)/demand!B6,4)",
  "A4": "=demand!A7",
  "B4": "=ROUND(AVERAGE(demand!B4:B6),1)",
  "C4": "=ROUND(B4-demand!B7,1)",
  "D4": "=ROUND(ABS(C4)/demand!B7,4)",
  "A5": "=demand!A8",
  "B5": "=ROUND(AVERAGE(demand!B5:B7),1)",
  "C5": "=ROUND(B5-demand!B8,1)",
  "D5": "=ROUND(ABS(C5)/demand!B8,4)",
  "A6": "=demand!A9",
  "B6": "=ROUND(AVERAGE(demand!B6:B8),1)",
  "C6": "=ROUND(B6-demand!B9,1)",
  "D6": "=ROUND(ABS(C6)/demand!B9,4)",
  "A7": "=demand!A10",
  "B7": "=ROUND(AVERAGE(demand!B7:B9),1)",
  "C7": "=ROUND(B7-demand!B10,1)",
  "D7": "=ROUND(ABS(C7)/demand!B10,4)",
  "A8": "=demand!A11",
  "B8": "=ROUND(AVERAGE(demand!B8:B10),1)",
  "C8": "=ROUND(B8-demand!B11,1)",
  "D8": "=ROUND(ABS(C8)/demand!B11,4)",
  "A9": "=demand!A12",
  "B9": "=ROUND(AVERAGE(demand!B9:B11),1)",
  "C9": "=ROUND(B9-demand!B12,1)",
  "D9": "=ROUND(ABS(C9)/demand!B12,4)",
  "A10": "=demand!A13",
  "B10": "=ROUND(AVERAGE(demand!B10:B12),1)",
  "C10": "=ROUND(B10-demand!B13,1)",
  "D10": "=ROUND(ABS(C10)/demand!B13,4)"
}
```

## Common mistakes

- Includes the month being forecast -> on forecast day that number does not exist yet
- Computes actual − forecast -> an over-forecast shows as negative
- Divides by the forecast -> the error is measured against what really happened

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
