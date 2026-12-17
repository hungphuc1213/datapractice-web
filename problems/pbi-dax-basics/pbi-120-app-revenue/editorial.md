## Walkthrough

Filters stack: the status filter inside `[Revenue]`, the channel filter of `App Revenue` and the year of the visual. A filter on a dimension column reaches the orders through the relationship.

## Reference solution

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

App Revenue =
CALCULATE ( [Revenue], dim_channel[channel_name] = "App" )
```

## Common mistakes

- starts from Total Revenue (all statuses)
