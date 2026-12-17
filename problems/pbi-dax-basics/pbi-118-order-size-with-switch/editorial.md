## Walkthrough

`SWITCH ( TRUE (), ... )` returns the result of the first true condition, so test the highest threshold first. The new column can then be used as rows of a visual, like any column.

## Reference solution

```dax
fact_orders[order_size] =
SWITCH (
    TRUE (),
    fact_orders[sales_amount] >= 5000000, "Large",
    fact_orders[sales_amount] >= 1000000, "Medium",
    "Small"
)

Total Orders = COUNTROWS ( fact_orders )

Total Revenue = SUM ( fact_orders[sales_amount] )
```

## Common mistakes

- Medium tested first
