## Approach

1. With TRUE, VLOOKUP walks down a list **sorted ascending** and stops at the last value <= the key.
2. `=VLOOKUP(orders!D2,qty_discounts!$A$2:$B$5,2,TRUE)`: 7 units with thresholds 1 / 5 / 10 / 20 -> the 5 tier.
3. Fill down. The XLOOKUP equivalent is `XLOOKUP(qty, thresholds, rates, , -1)` (exact or next smaller).

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=VLOOKUP(orders!D2,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A3": "=orders!A3",
  "B3": "=VLOOKUP(orders!D3,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A4": "=orders!A4",
  "B4": "=VLOOKUP(orders!D4,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A5": "=orders!A5",
  "B5": "=VLOOKUP(orders!D5,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A6": "=orders!A6",
  "B6": "=VLOOKUP(orders!D6,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A7": "=orders!A7",
  "B7": "=VLOOKUP(orders!D7,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A8": "=orders!A8",
  "B8": "=VLOOKUP(orders!D8,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A9": "=orders!A9",
  "B9": "=VLOOKUP(orders!D9,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A10": "=orders!A10",
  "B10": "=VLOOKUP(orders!D10,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A11": "=orders!A11",
  "B11": "=VLOOKUP(orders!D11,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A12": "=orders!A12",
  "B12": "=VLOOKUP(orders!D12,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A13": "=orders!A13",
  "B13": "=VLOOKUP(orders!D13,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A14": "=orders!A14",
  "B14": "=VLOOKUP(orders!D14,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A15": "=orders!A15",
  "B15": "=VLOOKUP(orders!D15,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A16": "=orders!A16",
  "B16": "=VLOOKUP(orders!D16,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A17": "=orders!A17",
  "B17": "=VLOOKUP(orders!D17,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A18": "=orders!A18",
  "B18": "=VLOOKUP(orders!D18,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A19": "=orders!A19",
  "B19": "=VLOOKUP(orders!D19,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A20": "=orders!A20",
  "B20": "=VLOOKUP(orders!D20,qty_discounts!$A$2:$B$5,2,TRUE)",
  "A21": "=orders!A21",
  "B21": "=VLOOKUP(orders!D21,qty_discounts!$A$2:$B$5,2,TRUE)"
}
```

## Common mistakes

- Uses FALSE (exact match) -> a quantity that is not exactly a threshold returns #N/A
- Takes the next larger threshold (XLOOKUP match_mode 1) -> a tier starts AT its threshold, use the largest threshold <= qty
- Uses a relative table -> filled down it slides off the tiers

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
