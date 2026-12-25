## Approach

1. `SUM($B$2:B2)` grows when you fill down: only the start is fixed.
2. Fix the whole range inside `RANK`.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=defects!A2",
  "B2": "=ROUND(SUM(defects!$B$2:B2)/SUM(defects!$B$2:$B$8),4)",
  "C2": "=IF((SUM(defects!$B$2:B2)-defects!B2)/SUM(defects!$B$2:$B$8)<0.8,\"Focus\",\"Later\")",
  "D2": "=defects!B2*defects!C2",
  "E2": "=RANK(D2,$D$2:$D$8)",
  "A3": "=defects!A3",
  "B3": "=ROUND(SUM(defects!$B$2:B3)/SUM(defects!$B$2:$B$8),4)",
  "C3": "=IF((SUM(defects!$B$2:B3)-defects!B3)/SUM(defects!$B$2:$B$8)<0.8,\"Focus\",\"Later\")",
  "D3": "=defects!B3*defects!C3",
  "E3": "=RANK(D3,$D$2:$D$8)",
  "A4": "=defects!A4",
  "B4": "=ROUND(SUM(defects!$B$2:B4)/SUM(defects!$B$2:$B$8),4)",
  "C4": "=IF((SUM(defects!$B$2:B4)-defects!B4)/SUM(defects!$B$2:$B$8)<0.8,\"Focus\",\"Later\")",
  "D4": "=defects!B4*defects!C4",
  "E4": "=RANK(D4,$D$2:$D$8)",
  "A5": "=defects!A5",
  "B5": "=ROUND(SUM(defects!$B$2:B5)/SUM(defects!$B$2:$B$8),4)",
  "C5": "=IF((SUM(defects!$B$2:B5)-defects!B5)/SUM(defects!$B$2:$B$8)<0.8,\"Focus\",\"Later\")",
  "D5": "=defects!B5*defects!C5",
  "E5": "=RANK(D5,$D$2:$D$8)",
  "A6": "=defects!A6",
  "B6": "=ROUND(SUM(defects!$B$2:B6)/SUM(defects!$B$2:$B$8),4)",
  "C6": "=IF((SUM(defects!$B$2:B6)-defects!B6)/SUM(defects!$B$2:$B$8)<0.8,\"Focus\",\"Later\")",
  "D6": "=defects!B6*defects!C6",
  "E6": "=RANK(D6,$D$2:$D$8)",
  "A7": "=defects!A7",
  "B7": "=ROUND(SUM(defects!$B$2:B7)/SUM(defects!$B$2:$B$8),4)",
  "C7": "=IF((SUM(defects!$B$2:B7)-defects!B7)/SUM(defects!$B$2:$B$8)<0.8,\"Focus\",\"Later\")",
  "D7": "=defects!B7*defects!C7",
  "E7": "=RANK(D7,$D$2:$D$8)",
  "A8": "=defects!A8",
  "B8": "=ROUND(SUM(defects!$B$2:B8)/SUM(defects!$B$2:$B$8),4)",
  "C8": "=IF((SUM(defects!$B$2:B8)-defects!B8)/SUM(defects!$B$2:$B$8)<0.8,\"Focus\",\"Later\")",
  "D8": "=defects!B8*defects!C8",
  "E8": "=RANK(D8,$D$2:$D$8)"
}
```

## Common mistakes

- Shows the share of the row alone -> it never adds up to 100%
- Compares the share including the row -> the defect crossing 80% is lost
- Ranks by the number of cases -> the rare but expensive defect stays at the bottom

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
