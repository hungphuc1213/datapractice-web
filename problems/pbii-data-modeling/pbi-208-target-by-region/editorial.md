## Walkthrough

`VALUES ( dim_customer[region] )` is the list of regions visible in the cell. `TREATAS` applies that list to `fact_target[region]` as if a relationship existed. The *Unknown* region has revenue but no target, so its target stays blank, which is the truth. When many measures need this link, a small `dim_region` table related to both sides is the better long-term design.

## Reference solution

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Target =
CALCULATE (
    SUM ( fact_target[target_amount] ),
    TREATAS ( VALUES ( dim_customer[region] ), fact_target[region] )
)

Achievement % = DIVIDE ( [Revenue], [Target] )
```

## Common mistakes

- no link between the region and the target: every row shows the company target
