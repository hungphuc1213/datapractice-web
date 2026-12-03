## Approach

1. `$` freezes what follows it: `$A$2` keeps both the column and the row when the formula is copied.
2. `B2`: `=ROUND(products!E2*(1+settings!$A$2),2)`. The parentheses make Excel add 1 + rate first.
3. Fill `A2:B2` down to row 11: `products!E2` moves to E3, E4… while `settings!$A$2` stays.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=products!A2",
  "B2": "=ROUND(products!E2*(1+settings!$A$2),2)",
  "A3": "=products!A3",
  "B3": "=ROUND(products!E3*(1+settings!$A$2),2)",
  "A4": "=products!A4",
  "B4": "=ROUND(products!E4*(1+settings!$A$2),2)",
  "A5": "=products!A5",
  "B5": "=ROUND(products!E5*(1+settings!$A$2),2)",
  "A6": "=products!A6",
  "B6": "=ROUND(products!E6*(1+settings!$A$2),2)",
  "A7": "=products!A7",
  "B7": "=ROUND(products!E7*(1+settings!$A$2),2)",
  "A8": "=products!A8",
  "B8": "=ROUND(products!E8*(1+settings!$A$2),2)",
  "A9": "=products!A9",
  "B9": "=ROUND(products!E9*(1+settings!$A$2),2)",
  "A10": "=products!A10",
  "B10": "=ROUND(products!E10*(1+settings!$A$2),2)",
  "A11": "=products!A11",
  "B11": "=ROUND(products!E11*(1+settings!$A$2),2)"
}
```

## Common mistakes

- Multiplies by the VAT rate only -> that is the tax amount, not the price with tax (use 1 + rate)
- Writes settings!A2 without $ -> after filling down the rate points to empty cells (A3, A4...) and VAT disappears
- Rounds the price before adding the tax -> ROUND must wrap the whole calculation

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
