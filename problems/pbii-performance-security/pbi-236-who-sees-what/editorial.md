## Walkthrough

`VALUES ( user_access[region] )` returns every region of the person, and `TREATAS` turns the list into a filter on `dim_customer`. `SELECTEDVALUE` only works for people with exactly one region and returns blank for the others. In Power BI Desktop the rule itself goes into Modeling > Manage roles, with `USERPRINCIPALNAME ()` for the person who is signed in. Compare **View as** with this table before you publish.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Visible Revenue = CALCULATE ( [Revenue], TREATAS ( VALUES ( user_access[region] ), dim_customer[region] ) )

Visible Share % = DIVIDE ( [Visible Revenue], [Revenue] )
```

## Common mistakes

- SELECTEDVALUE: people with two or more regions see nothing
- the list filters nothing: everyone sees the whole company
