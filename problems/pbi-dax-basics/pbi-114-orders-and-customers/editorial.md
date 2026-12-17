## Walkthrough

Each row of `fact_orders` is one order, so counting rows counts orders. `COUNT ( fact_orders[customer_id] )` would count order rows again; `DISTINCTCOUNT` counts each customer once.

## Reference solution

```dax
Total Orders = COUNTROWS ( fact_orders )

Customers = DISTINCTCOUNT ( fact_orders[customer_id] )
```

## Common mistakes

- COUNT instead of DISTINCTCOUNT
