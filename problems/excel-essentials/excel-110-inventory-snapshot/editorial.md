## Approach

1. `SUMPRODUCT(range1, range2)` multiplies the two ranges row by row and adds the products: `=SUMPRODUCT(products!F2:F11,products!D2:D11)`.
2. A weighted average divides that total by the total weight (units): `=ROUND(B2/A2,2)`.
3. Compare with the simple `AVERAGE` of costs: they differ as soon as products have different stock levels.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=SUM(products!F2:F11)",
  "B2": "=SUMPRODUCT(products!F2:F11,products!D2:D11)",
  "C2": "=ROUND(AVERAGE(products!E2:E11),2)",
  "D2": "=ROUND(B2/A2,2)"
}
```

## Common mistakes

- Multiplies the two totals (SUM × SUM) -> quantities and costs must be multiplied row by row: SUMPRODUCT
- Averages unit_cost directly -> products with more units must weigh more: inventory_cost ÷ total_units
- Weights the average price by stock -> avg_unit_price is the simple average of the price list

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
