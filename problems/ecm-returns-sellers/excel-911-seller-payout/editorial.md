## Approach

1. `MIN(fee, cap)` sets a ceiling.
2. Lock every setting with `$`.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=sellers!A2",
  "B2": "=ROUND((sellers!B2-sellers!C2)*sellers!D2,0)",
  "C2": "=MIN(sellers!E2*settings!$A$2,settings!$B$2)",
  "D2": "=sellers!B2-sellers!C2-B2-C2",
  "E2": "=IF(D2>=settings!$C$2,\"Pay\",\"Hold\")",
  "A3": "=sellers!A3",
  "B3": "=ROUND((sellers!B3-sellers!C3)*sellers!D3,0)",
  "C3": "=MIN(sellers!E3*settings!$A$2,settings!$B$2)",
  "D3": "=sellers!B3-sellers!C3-B3-C3",
  "E3": "=IF(D3>=settings!$C$2,\"Pay\",\"Hold\")",
  "A4": "=sellers!A4",
  "B4": "=ROUND((sellers!B4-sellers!C4)*sellers!D4,0)",
  "C4": "=MIN(sellers!E4*settings!$A$2,settings!$B$2)",
  "D4": "=sellers!B4-sellers!C4-B4-C4",
  "E4": "=IF(D4>=settings!$C$2,\"Pay\",\"Hold\")",
  "A5": "=sellers!A5",
  "B5": "=ROUND((sellers!B5-sellers!C5)*sellers!D5,0)",
  "C5": "=MIN(sellers!E5*settings!$A$2,settings!$B$2)",
  "D5": "=sellers!B5-sellers!C5-B5-C5",
  "E5": "=IF(D5>=settings!$C$2,\"Pay\",\"Hold\")",
  "A6": "=sellers!A6",
  "B6": "=ROUND((sellers!B6-sellers!C6)*sellers!D6,0)",
  "C6": "=MIN(sellers!E6*settings!$A$2,settings!$B$2)",
  "D6": "=sellers!B6-sellers!C6-B6-C6",
  "E6": "=IF(D6>=settings!$C$2,\"Pay\",\"Hold\")",
  "A7": "=sellers!A7",
  "B7": "=ROUND((sellers!B7-sellers!C7)*sellers!D7,0)",
  "C7": "=MIN(sellers!E7*settings!$A$2,settings!$B$2)",
  "D7": "=sellers!B7-sellers!C7-B7-C7",
  "E7": "=IF(D7>=settings!$C$2,\"Pay\",\"Hold\")",
  "A8": "=sellers!A8",
  "B8": "=ROUND((sellers!B8-sellers!C8)*sellers!D8,0)",
  "C8": "=MIN(sellers!E8*settings!$A$2,settings!$B$2)",
  "D8": "=sellers!B8-sellers!C8-B8-C8",
  "E8": "=IF(D8>=settings!$C$2,\"Pay\",\"Hold\")"
}
```

## Common mistakes

- Charges commission on refunded orders too
- Forgets the weekly cap
- Pays the seller for refunded orders

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
