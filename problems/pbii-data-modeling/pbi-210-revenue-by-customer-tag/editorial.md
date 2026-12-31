## Walkthrough

The tag filters the bridge, but the filter stops there: it does not climb from the bridge up to `dim_customer`. Passing the bridge as a `CALCULATE` filter carries its visible customers over to the orders. `CROSSFILTER ( bridge_customer_tag[customer_id], dim_customer[customer_id], BOTH )` gives the same rows. The shares do not add up to 100%, and they should not: a customer with two tags is counted under both.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Tagged Revenue = CALCULATE ( [Revenue], bridge_customer_tag )

Tag Share % = DIVIDE ( [Tagged Revenue], [Revenue] )
```

## Common mistakes

- the tag does not reach the orders: 100% on every row
