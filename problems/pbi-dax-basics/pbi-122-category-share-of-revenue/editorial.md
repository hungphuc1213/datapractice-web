## Walkthrough

In the Electronics row the numerator is filtered on Electronics; `ALL ( dim_product )` removes the product filters, so the denominator is the revenue of every category. The rows add up to 100%.

## Reference solution

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

Revenue % of Total =
DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_product ) ) )
```

## Common mistakes

- no ALL: every row is 100%
