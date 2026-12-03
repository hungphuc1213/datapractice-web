## Approach

1. Excel follows the usual order of operations: `*` and `/` before `+` and `−`. Put the profit in parentheses: `(products!E2-products!D2)`.
2. `B2`: `=ROUND((products!E2-products!D2)/products!D2,4)`; `C2`: same profit divided by `products!E2`.
3. Fill down. Margin is always smaller than markup for a profitable product.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=products!A2",
  "B2": "=ROUND((products!E2-products!D2)/products!D2,4)",
  "C2": "=ROUND((products!E2-products!D2)/products!E2,4)",
  "A3": "=products!A3",
  "B3": "=ROUND((products!E3-products!D3)/products!D3,4)",
  "C3": "=ROUND((products!E3-products!D3)/products!E3,4)",
  "A4": "=products!A4",
  "B4": "=ROUND((products!E4-products!D4)/products!D4,4)",
  "C4": "=ROUND((products!E4-products!D4)/products!E4,4)",
  "A5": "=products!A5",
  "B5": "=ROUND((products!E5-products!D5)/products!D5,4)",
  "C5": "=ROUND((products!E5-products!D5)/products!E5,4)",
  "A6": "=products!A6",
  "B6": "=ROUND((products!E6-products!D6)/products!D6,4)",
  "C6": "=ROUND((products!E6-products!D6)/products!E6,4)",
  "A7": "=products!A7",
  "B7": "=ROUND((products!E7-products!D7)/products!D7,4)",
  "C7": "=ROUND((products!E7-products!D7)/products!E7,4)",
  "A8": "=products!A8",
  "B8": "=ROUND((products!E8-products!D8)/products!D8,4)",
  "C8": "=ROUND((products!E8-products!D8)/products!E8,4)",
  "A9": "=products!A9",
  "B9": "=ROUND((products!E9-products!D9)/products!D9,4)",
  "C9": "=ROUND((products!E9-products!D9)/products!E9,4)",
  "A10": "=products!A10",
  "B10": "=ROUND((products!E10-products!D10)/products!D10,4)",
  "C10": "=ROUND((products!E10-products!D10)/products!E10,4)",
  "A11": "=products!A11",
  "B11": "=ROUND((products!E11-products!D11)/products!D11,4)",
  "C11": "=ROUND((products!E11-products!D11)/products!E11,4)"
}
```

## Common mistakes

- Swaps the denominators -> markup divides the profit by the cost, margin divides it by the price
- Forgets the parentheses: E2-D2/D2 divides first -> (E2-D2)/D2
- Multiplies by 100 -> keep the decimal (0.4250); the % format is only how the cell is displayed

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
