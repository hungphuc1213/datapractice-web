## Walkthrough

The column multiplies each row's own quantity and price (row context); the measure then sums the column in each cell of the visual (filter context). Compare it with `sales_amount`: the gap is the total discount.

## Reference solution

```dax
fact_orders[gross_amount] = fact_orders[quantity] * fact_orders[unit_price]

Gross Amount = SUM ( fact_orders[gross_amount] )
```

## Common mistakes

- sums sales_amount (already discounted)
