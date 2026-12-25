## Approach

1. `SQRT` for the lead time, `ROUNDUP(…,0)` for whole units.
2. Expected demand during the lead time + buffer = reorder point.
3. Compare the inventory position (on hand + on order), not only the shelf.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=stock!A2",
  "B2": "=ROUNDUP(settings!$A$2*stock!C2*SQRT(stock!D2),0)",
  "C2": "=stock!B2*stock!D2+B2",
  "D2": "=IF(stock!E2+stock!F2<=C2,\"Order\",\"Wait\")",
  "A3": "=stock!A3",
  "B3": "=ROUNDUP(settings!$A$2*stock!C3*SQRT(stock!D3),0)",
  "C3": "=stock!B3*stock!D3+B3",
  "D3": "=IF(stock!E3+stock!F3<=C3,\"Order\",\"Wait\")",
  "A4": "=stock!A4",
  "B4": "=ROUNDUP(settings!$A$2*stock!C4*SQRT(stock!D4),0)",
  "C4": "=stock!B4*stock!D4+B4",
  "D4": "=IF(stock!E4+stock!F4<=C4,\"Order\",\"Wait\")",
  "A5": "=stock!A5",
  "B5": "=ROUNDUP(settings!$A$2*stock!C5*SQRT(stock!D5),0)",
  "C5": "=stock!B5*stock!D5+B5",
  "D5": "=IF(stock!E5+stock!F5<=C5,\"Order\",\"Wait\")",
  "A6": "=stock!A6",
  "B6": "=ROUNDUP(settings!$A$2*stock!C6*SQRT(stock!D6),0)",
  "C6": "=stock!B6*stock!D6+B6",
  "D6": "=IF(stock!E6+stock!F6<=C6,\"Order\",\"Wait\")",
  "A7": "=stock!A7",
  "B7": "=ROUNDUP(settings!$A$2*stock!C7*SQRT(stock!D7),0)",
  "C7": "=stock!B7*stock!D7+B7",
  "D7": "=IF(stock!E7+stock!F7<=C7,\"Order\",\"Wait\")",
  "A8": "=stock!A8",
  "B8": "=ROUNDUP(settings!$A$2*stock!C8*SQRT(stock!D8),0)",
  "C8": "=stock!B8*stock!D8+B8",
  "D8": "=IF(stock!E8+stock!F8<=C8,\"Order\",\"Wait\")",
  "A9": "=stock!A9",
  "B9": "=ROUNDUP(settings!$A$2*stock!C9*SQRT(stock!D9),0)",
  "C9": "=stock!B9*stock!D9+B9",
  "D9": "=IF(stock!E9+stock!F9<=C9,\"Order\",\"Wait\")"
}
```

## Common mistakes

- Multiplies by the lead time itself -> daily ups and downs partly cancel out, so the risk grows with its square root
- Leaves out the safety stock -> half of the time, demand is above average and the shelf is empty
- Forgets the units already ordered -> the same need is ordered twice

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
