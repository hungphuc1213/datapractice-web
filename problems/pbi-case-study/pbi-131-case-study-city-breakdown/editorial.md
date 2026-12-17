## Walkthrough

The bar chart sorted by `[Revenue]` shows which city leads; the share makes the gap readable. Ha Noi and Ho Chi Minh City are close: read the values, not the bar lengths.

## Reference solution

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

City % =
DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer[city] ) ) )
```

## Common mistakes

- ALL on the region instead of the city
