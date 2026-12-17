## Walkthrough

The denominator `[Total Orders]` has no status filter: it counts every order of the channel.

## Reference solution

```dax
Total Orders = COUNTROWS ( fact_orders )

Cancelled Orders =
CALCULATE ( [Total Orders], fact_orders[status] = "Cancelled" )

Cancellation Rate = DIVIDE ( [Cancelled Orders], [Total Orders] )
```

## Common mistakes

- divides by completed orders
