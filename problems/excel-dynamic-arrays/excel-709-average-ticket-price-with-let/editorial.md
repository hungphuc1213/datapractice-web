## Approach

1. `LET(name, value, calculation)` gives a name to an intermediate result inside one formula.
2. `f` = the TRUE/FALSE array `sales!C2:C21=settings!$A$2`; then `SUM(FILTER(sales!E2:E21,f))` and `SUM(FILTER(sales!D2:D21,f))`.
3. B2: `=LET(f,sales!C2:C21=settings!$A$2,ROUND(SUM(FILTER(sales!E2:E21,f))/SUM(FILTER(sales!D2:D21,f)),2))`.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=settings!$A$2",
  "B2": "=LET(f,sales!C2:C21=settings!$A$2,ROUND(SUM(FILTER(sales!E2:E21,f))/SUM(FILTER(sales!D2:D21,f)),2))"
}
```

## Common mistakes

- Averages amount/tickets order by order -> a 1-ticket order weighs as much as an 8-ticket order; divide the totals
- Uses every order -> only the orders of the city count
- Does not round -> the price is shown to the cent

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
