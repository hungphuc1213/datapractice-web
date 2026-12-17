## Walkthrough

A measure can reuse other measures: `[Total Revenue]` and `[Total Orders]` are evaluated in the same cell, then divided. `DIVIDE` returns BLANK instead of an error when the denominator is 0.

## Reference solution

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Total Orders = COUNTROWS ( fact_orders )

AOV = DIVIDE ( [Total Revenue], [Total Orders] )
```

## Common mistakes

- divides by the number of customers
