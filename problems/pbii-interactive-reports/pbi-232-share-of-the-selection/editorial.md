## Walkthrough

`ALL` removes every filter on the column, the slicer included. `ALLSELECTED` removes the filter that comes from the row and keeps the one from the slicer. Both are useful: `ALL` answers "share of the company", `ALLSELECTED` "share of what I am looking at". Say in the title which one is shown.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Share of Selection % =
DIVIDE (
    [Revenue],
    CALCULATE ( [Revenue], ALLSELECTED ( dim_product[category] ) )
)
```

## Common mistakes

- ALL ignores the slicer: the shares refer to all five categories
- the row filter stays: 100% everywhere
