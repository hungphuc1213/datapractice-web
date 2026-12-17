## Walkthrough

Keep numerator and denominator on the same orders: completed revenue divided by every order understates the AOV.

## Reference solution

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

Total Orders = COUNTROWS ( fact_orders )

Completed Orders =
CALCULATE ( [Total Orders], fact_orders[status] = "Completed" )

Completed Cost =
CALCULATE ( SUM ( fact_orders[cost_amount] ), fact_orders[status] = "Completed" )

AOV (Completed) = DIVIDE ( [Revenue], [Completed Orders] )

Margin % (Completed) = DIVIDE ( [Revenue] - [Completed Cost], [Revenue] )
```

## Common mistakes

- AOV divided by every order
