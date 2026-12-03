## Approach

1. `B2`: `=products!F2*products!D2` (units × cost).
2. `C2`: reuse `B2` instead of repeating the calculation: `=ROUND(B2*settings!$B$2,-3)`. A negative number of digits rounds to the left of the decimal point (-3 = thousands).
3. Fill `A2:C2` down to row 11.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=products!A2",
  "B2": "=products!F2*products!D2",
  "C2": "=ROUND(B2*settings!$B$2,-3)",
  "A3": "=products!A3",
  "B3": "=products!F3*products!D3",
  "C3": "=ROUND(B3*settings!$B$2,-3)",
  "A4": "=products!A4",
  "B4": "=products!F4*products!D4",
  "C4": "=ROUND(B4*settings!$B$2,-3)",
  "A5": "=products!A5",
  "B5": "=products!F5*products!D5",
  "C5": "=ROUND(B5*settings!$B$2,-3)",
  "A6": "=products!A6",
  "B6": "=products!F6*products!D6",
  "C6": "=ROUND(B6*settings!$B$2,-3)",
  "A7": "=products!A7",
  "B7": "=products!F7*products!D7",
  "C7": "=ROUND(B7*settings!$B$2,-3)",
  "A8": "=products!A8",
  "B8": "=products!F8*products!D8",
  "C8": "=ROUND(B8*settings!$B$2,-3)",
  "A9": "=products!A9",
  "B9": "=products!F9*products!D9",
  "C9": "=ROUND(B9*settings!$B$2,-3)",
  "A10": "=products!A10",
  "B10": "=products!F10*products!D10",
  "C10": "=ROUND(B10*settings!$B$2,-3)",
  "A11": "=products!A11",
  "B11": "=products!F11*products!D11",
  "C11": "=ROUND(B11*settings!$B$2,-3)"
}
```

## Common mistakes

- Values the stock at the selling price (unit_price) -> stock is valued at cost
- Writes settings!B2 without $ -> from row 3 on the rate cell is empty and the VND value becomes 0
- Rounds with ROUND(..., 0) -> the task asks for the nearest thousand: ROUND(..., -3)

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
