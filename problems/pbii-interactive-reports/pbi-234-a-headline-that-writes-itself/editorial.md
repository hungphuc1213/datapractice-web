## Walkthrough

A blank achievement is not "behind", but `BLANK () >= 0.95` is false and `SWITCH` falls through to the last answer. Test for the missing target first. `FORMAT` returns text, which is fine for a title and wrong for a column you want to sort or add up. Use `Headline` in Format > Title > fx, and a similar measure that returns a colour for conditional formatting.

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

Status =
SWITCH (
    TRUE (),
    ISBLANK ( [Target] ), "No target",
    [Achievement %] >= 1, "On target",
    [Achievement %] >= 0.95, "Close",
    "Behind"
)

Headline =
VAR Region = SELECTEDVALUE ( dim_customer[region] )
RETURN
    IF (
        ISBLANK ( [Target] ),
        Region & ": no target",
        Region & ": " & FORMAT ( [Achievement %], "0.0%" ) & " of target"
    )
```

## Common mistakes

- the region without a target is reported as Behind
- the lower limit is tested first: nobody is ever On target
