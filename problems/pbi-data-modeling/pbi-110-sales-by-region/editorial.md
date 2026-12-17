## Walkthrough

In each row of the visual, `dim_customer[region]` filters `dim_customer`; the relationship `dim_customer[customer_id]` (1) → `fact_orders[customer_id]` (*) carries the filter to the orders, and `SUM` adds only that region's sales.

## Reference solution

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )
```

## Common mistakes

- averages the sales instead of summing them
