## Approach

1. Count over count, money over money.
2. 0.0025 = 0.25% = 25 bp.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=merchants!A2",
  "B2": "=ROUND(merchants!D2/merchants!B2,4)",
  "C2": "=ROUND(merchants!E2/merchants!C2*10000,1)",
  "D2": "=IF(OR(B2>settings!$A$2,C2>settings!$B$2),\"Alert\",\"OK\")",
  "A3": "=merchants!A3",
  "B3": "=ROUND(merchants!D3/merchants!B3,4)",
  "C3": "=ROUND(merchants!E3/merchants!C3*10000,1)",
  "D3": "=IF(OR(B3>settings!$A$2,C3>settings!$B$2),\"Alert\",\"OK\")",
  "A4": "=merchants!A4",
  "B4": "=ROUND(merchants!D4/merchants!B4,4)",
  "C4": "=ROUND(merchants!E4/merchants!C4*10000,1)",
  "D4": "=IF(OR(B4>settings!$A$2,C4>settings!$B$2),\"Alert\",\"OK\")",
  "A5": "=merchants!A5",
  "B5": "=ROUND(merchants!D5/merchants!B5,4)",
  "C5": "=ROUND(merchants!E5/merchants!C5*10000,1)",
  "D5": "=IF(OR(B5>settings!$A$2,C5>settings!$B$2),\"Alert\",\"OK\")",
  "A6": "=merchants!A6",
  "B6": "=ROUND(merchants!D6/merchants!B6,4)",
  "C6": "=ROUND(merchants!E6/merchants!C6*10000,1)",
  "D6": "=IF(OR(B6>settings!$A$2,C6>settings!$B$2),\"Alert\",\"OK\")",
  "A7": "=merchants!A7",
  "B7": "=ROUND(merchants!D7/merchants!B7,4)",
  "C7": "=ROUND(merchants!E7/merchants!C7*10000,1)",
  "D7": "=IF(OR(B7>settings!$A$2,C7>settings!$B$2),\"Alert\",\"OK\")",
  "A8": "=merchants!A8",
  "B8": "=ROUND(merchants!D8/merchants!B8,4)",
  "C8": "=ROUND(merchants!E8/merchants!C8*10000,1)",
  "D8": "=IF(OR(B8>settings!$A$2,C8>settings!$B$2),\"Alert\",\"OK\")"
}
```

## Common mistakes

- Divides a number of disputes by an amount of money
- Multiplies by 100 -> that is a percentage; 1% is 100 basis points
- Uses AND -> a merchant must break both limits before anyone looks

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
