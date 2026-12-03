## Approach

1. In `A2` type `=products!A2`: the cell shows the first product ID.
2. In `B2` type `=products!E2-products!D2` (price minus cost of the same row).
3. Select `A2:B11` and fill down. References without `$` are **relative**: in row 3 they become `products!A3`, `products!E3-products!D3`, and so on.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=products!A2",
  "B2": "=products!E2-products!D2",
  "A3": "=products!A3",
  "B3": "=products!E3-products!D3",
  "A4": "=products!A4",
  "B4": "=products!E4-products!D4",
  "A5": "=products!A5",
  "B5": "=products!E5-products!D5",
  "A6": "=products!A6",
  "B6": "=products!E6-products!D6",
  "A7": "=products!A7",
  "B7": "=products!E7-products!D7",
  "A8": "=products!A8",
  "B8": "=products!E8-products!D8",
  "A9": "=products!A9",
  "B9": "=products!E9-products!D9",
  "A10": "=products!A10",
  "B10": "=products!E10-products!D10",
  "A11": "=products!A11",
  "B11": "=products!E11-products!D11"
}
```

## Common mistakes

- Starts at products!A3 -> every product_id is one row off from its margin
- Subtracts the price from the cost -> every margin has the wrong sign
- Anchors the row (E$2 - D$2) -> every row shows the margin of the first product

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
