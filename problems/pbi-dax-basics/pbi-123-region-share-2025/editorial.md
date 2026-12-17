## Walkthrough

`ALL` on one column removes only that column's filter, so the 2025 slicer still applies to the denominator. `ALL ( fact_orders )` would remove every filter reaching the orders, the year included.

## Reference solution

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

Region % =
DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer[region] ) ) )
```

## Common mistakes

- ALL(fact_orders) also removes the year
