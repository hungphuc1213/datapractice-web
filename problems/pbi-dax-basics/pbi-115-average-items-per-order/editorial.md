## Walkthrough

`AVERAGE` divides the sum of the column by the number of non-blank values in the cell's rows.

## Reference solution

```dax
Avg Quantity = AVERAGE ( fact_orders[quantity] )
```

## Common mistakes

- maximum instead of average
