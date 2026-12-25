## Approach

1. Choose each denominator with one question: which orders could have failed this rule?
2. Add three `IF(…,1,0)` to count the breaches.
3. Lock the settings row with `$`.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=sellers!A2",
  "B2": "=ROUND(sellers!D2/(sellers!B2-sellers!C2),4)",
  "C2": "=ROUND(sellers!C2/sellers!B2,4)",
  "D2": "=IF(B2>settings!$A$2,1,0)+IF(C2>settings!$B$2,1,0)+IF(sellers!E2<settings!$C$2,1,0)",
  "E2": "=IF(D2=0,\"Keep\",IF(D2=1,\"Coach\",\"Suspend ads\"))",
  "A3": "=sellers!A3",
  "B3": "=ROUND(sellers!D3/(sellers!B3-sellers!C3),4)",
  "C3": "=ROUND(sellers!C3/sellers!B3,4)",
  "D3": "=IF(B3>settings!$A$2,1,0)+IF(C3>settings!$B$2,1,0)+IF(sellers!E3<settings!$C$2,1,0)",
  "E3": "=IF(D3=0,\"Keep\",IF(D3=1,\"Coach\",\"Suspend ads\"))",
  "A4": "=sellers!A4",
  "B4": "=ROUND(sellers!D4/(sellers!B4-sellers!C4),4)",
  "C4": "=ROUND(sellers!C4/sellers!B4,4)",
  "D4": "=IF(B4>settings!$A$2,1,0)+IF(C4>settings!$B$2,1,0)+IF(sellers!E4<settings!$C$2,1,0)",
  "E4": "=IF(D4=0,\"Keep\",IF(D4=1,\"Coach\",\"Suspend ads\"))",
  "A5": "=sellers!A5",
  "B5": "=ROUND(sellers!D5/(sellers!B5-sellers!C5),4)",
  "C5": "=ROUND(sellers!C5/sellers!B5,4)",
  "D5": "=IF(B5>settings!$A$2,1,0)+IF(C5>settings!$B$2,1,0)+IF(sellers!E5<settings!$C$2,1,0)",
  "E5": "=IF(D5=0,\"Keep\",IF(D5=1,\"Coach\",\"Suspend ads\"))",
  "A6": "=sellers!A6",
  "B6": "=ROUND(sellers!D6/(sellers!B6-sellers!C6),4)",
  "C6": "=ROUND(sellers!C6/sellers!B6,4)",
  "D6": "=IF(B6>settings!$A$2,1,0)+IF(C6>settings!$B$2,1,0)+IF(sellers!E6<settings!$C$2,1,0)",
  "E6": "=IF(D6=0,\"Keep\",IF(D6=1,\"Coach\",\"Suspend ads\"))",
  "A7": "=sellers!A7",
  "B7": "=ROUND(sellers!D7/(sellers!B7-sellers!C7),4)",
  "C7": "=ROUND(sellers!C7/sellers!B7,4)",
  "D7": "=IF(B7>settings!$A$2,1,0)+IF(C7>settings!$B$2,1,0)+IF(sellers!E7<settings!$C$2,1,0)",
  "E7": "=IF(D7=0,\"Keep\",IF(D7=1,\"Coach\",\"Suspend ads\"))",
  "A8": "=sellers!A8",
  "B8": "=ROUND(sellers!D8/(sellers!B8-sellers!C8),4)",
  "C8": "=ROUND(sellers!C8/sellers!B8,4)",
  "D8": "=IF(B8>settings!$A$2,1,0)+IF(C8>settings!$B$2,1,0)+IF(sellers!E8<settings!$C$2,1,0)",
  "E8": "=IF(D8=0,\"Keep\",IF(D8=1,\"Coach\",\"Suspend ads\"))",
  "A9": "=sellers!A9",
  "B9": "=ROUND(sellers!D9/(sellers!B9-sellers!C9),4)",
  "C9": "=ROUND(sellers!C9/sellers!B9,4)",
  "D9": "=IF(B9>settings!$A$2,1,0)+IF(C9>settings!$B$2,1,0)+IF(sellers!E9<settings!$C$2,1,0)",
  "E9": "=IF(D9=0,\"Keep\",IF(D9=1,\"Coach\",\"Suspend ads\"))"
}
```

## Common mistakes

- Divides late orders by all orders -> a cancelled order was never shipped, so it cannot be late
- Uses >= and <= -> a seller exactly on the limit is punished
- Forgets the $ signs -> from row 3 the limits are empty cells

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
