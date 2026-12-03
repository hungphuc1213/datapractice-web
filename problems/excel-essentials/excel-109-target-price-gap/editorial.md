## Approach

1. Margin is profit ÷ price, so price = cost ÷ (1 − margin). Example: cost 60 and margin 40% give 60 ÷ 0.6 = 100.
2. `B2`: `=ROUND(products!D2/(1-settings!$C$2),2)`; the parentheses make the subtraction happen before the division.
3. `C2`: `=ROUND(products!E2-B2,2)`, then fill `A2:C2` down to row 11.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=products!A2",
  "B2": "=ROUND(products!D2/(1-settings!$C$2),2)",
  "C2": "=ROUND(products!E2-B2,2)",
  "A3": "=products!A3",
  "B3": "=ROUND(products!D3/(1-settings!$C$2),2)",
  "C3": "=ROUND(products!E3-B3,2)",
  "A4": "=products!A4",
  "B4": "=ROUND(products!D4/(1-settings!$C$2),2)",
  "C4": "=ROUND(products!E4-B4,2)",
  "A5": "=products!A5",
  "B5": "=ROUND(products!D5/(1-settings!$C$2),2)",
  "C5": "=ROUND(products!E5-B5,2)",
  "A6": "=products!A6",
  "B6": "=ROUND(products!D6/(1-settings!$C$2),2)",
  "C6": "=ROUND(products!E6-B6,2)",
  "A7": "=products!A7",
  "B7": "=ROUND(products!D7/(1-settings!$C$2),2)",
  "C7": "=ROUND(products!E7-B7,2)",
  "A8": "=products!A8",
  "B8": "=ROUND(products!D8/(1-settings!$C$2),2)",
  "C8": "=ROUND(products!E8-B8,2)",
  "A9": "=products!A9",
  "B9": "=ROUND(products!D9/(1-settings!$C$2),2)",
  "C9": "=ROUND(products!E9-B9,2)",
  "A10": "=products!A10",
  "B10": "=ROUND(products!D10/(1-settings!$C$2),2)",
  "C10": "=ROUND(products!E10-B10,2)",
  "A11": "=products!A11",
  "B11": "=ROUND(products!D11/(1-settings!$C$2),2)",
  "C11": "=ROUND(products!E11-B11,2)"
}
```

## Common mistakes

- Uses cost × (1 + margin) -> that is a markup on cost; a margin on the price needs cost ÷ (1 − margin)
- Writes settings!C2 without $ -> from row 3 the margin cell is empty and the target equals the cost
- Computes target − price -> the gap is price − target (negative when the product is too cheap)

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
