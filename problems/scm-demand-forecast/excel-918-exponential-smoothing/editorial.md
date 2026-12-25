## Approach

1. B2 is special: `=demand!B2`.
2. B3 uses `demand!B3` (February actual) and `B2` (February forecast).
3. Lock `settings!$A$2`, then fill down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=demand!A3",
  "B2": "=demand!B2",
  "C2": "=ROUND(B2-demand!B3,1)",
  "A3": "=demand!A4",
  "B3": "=ROUND(settings!$A$2*demand!B3+(1-settings!$A$2)*B2,1)",
  "C3": "=ROUND(B3-demand!B4,1)",
  "A4": "=demand!A5",
  "B4": "=ROUND(settings!$A$2*demand!B4+(1-settings!$A$2)*B3,1)",
  "C4": "=ROUND(B4-demand!B5,1)",
  "A5": "=demand!A6",
  "B5": "=ROUND(settings!$A$2*demand!B5+(1-settings!$A$2)*B4,1)",
  "C5": "=ROUND(B5-demand!B6,1)",
  "A6": "=demand!A7",
  "B6": "=ROUND(settings!$A$2*demand!B6+(1-settings!$A$2)*B5,1)",
  "C6": "=ROUND(B6-demand!B7,1)",
  "A7": "=demand!A8",
  "B7": "=ROUND(settings!$A$2*demand!B7+(1-settings!$A$2)*B6,1)",
  "C7": "=ROUND(B7-demand!B8,1)",
  "A8": "=demand!A9",
  "B8": "=ROUND(settings!$A$2*demand!B8+(1-settings!$A$2)*B7,1)",
  "C8": "=ROUND(B8-demand!B9,1)",
  "A9": "=demand!A10",
  "B9": "=ROUND(settings!$A$2*demand!B9+(1-settings!$A$2)*B8,1)",
  "C9": "=ROUND(B9-demand!B10,1)",
  "A10": "=demand!A11",
  "B10": "=ROUND(settings!$A$2*demand!B10+(1-settings!$A$2)*B9,1)",
  "C10": "=ROUND(B10-demand!B11,1)",
  "A11": "=demand!A12",
  "B11": "=ROUND(settings!$A$2*demand!B11+(1-settings!$A$2)*B10,1)",
  "C11": "=ROUND(B11-demand!B12,1)",
  "A12": "=demand!A13",
  "B12": "=ROUND(settings!$A$2*demand!B12+(1-settings!$A$2)*B11,1)",
  "C12": "=ROUND(B12-demand!B13,1)"
}
```

## Common mistakes

- Gives alpha to the old forecast -> the forecast reacts in the opposite way
- Uses the month being forecast -> that number is not known yet
- Forgets the $ signs -> alpha becomes 0 and the forecast never moves

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
