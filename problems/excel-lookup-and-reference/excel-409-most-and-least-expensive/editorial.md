## Approach

1. `MAX(prices)` gives the highest price but not the product.
2. `MATCH(MAX(prices), prices, 0)` gives its position; `INDEX(names, position)` gives the name.
3. Same pattern with MIN for the cheapest product.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=INDEX(products!$B$2:$B$11,MATCH(MAX(products!$D$2:$D$11),products!$D$2:$D$11,0))",
  "B2": "=MAX(products!$D$2:$D$11)",
  "C2": "=INDEX(products!$B$2:$B$11,MATCH(MIN(products!$D$2:$D$11),products!$D$2:$D$11,0))"
}
```

## Common mistakes

- Uses MAX(prices) as the row number -> MAX gives a price, not a position; find the position with MATCH
- INDEX starts at products!B1 (header) while MATCH starts at row 2 -> the name is one row above
- Uses MAX for the cheapest product -> the cheapest is MIN

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
