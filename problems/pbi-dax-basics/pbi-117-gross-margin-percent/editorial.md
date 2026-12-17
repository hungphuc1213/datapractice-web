## Walkthrough

A ratio of sums weights each order by its size. Never average a per-row margin. Formatting as % is display only: the measure returns 0.28 for 28%.

## Reference solution

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Total Cost = SUM ( fact_orders[cost_amount] )

Margin % = DIVIDE ( [Total Revenue] - [Total Cost], [Total Revenue] )
```

## Common mistakes

- divides by the cost (markup, not margin)
