## Walkthrough

The four channels add up to 100%: a quick check that the denominator is right.

## Reference solution

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

Channel % =
DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_channel ) ) )
```

## Common mistakes

- share of the all-status revenue
