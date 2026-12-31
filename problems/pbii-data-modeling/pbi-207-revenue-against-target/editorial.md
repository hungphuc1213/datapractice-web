## Walkthrough

Never relate two fact tables directly. Both are related to `dim_date`, so a month on the rows filters each of them on its own side. From July on there is no revenue yet: `Achievement %` is blank, not 0, because `DIVIDE` returns blank for a blank numerator.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Target = SUM ( fact_target[target_amount] )

Achievement % = DIVIDE ( [Revenue], [Target] )
```

## Common mistakes

- the ratio is upside down
- all order statuses in Revenue
