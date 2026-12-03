## Approach

1. Inside FILTER, AND/OR do not work row by row. Use arithmetic on the TRUE/FALSE arrays: `*` = AND, `+` = OR.
2. `(sales!C2:C21=settings!$A$2)*(sales!D2:D21>=settings!$B$2)` is 1 only where both are TRUE.
3. `=FILTER(sales!A2:D21, …,"None")` in A2.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=FILTER(sales!A2:D21,(sales!C2:C21=settings!$A$2)*(sales!D2:D21>=settings!$B$2),\"None\")"
}
```

## Common mistakes

- Adds the two conditions -> + means OR; AND is a multiplication
- Uses > min_tickets -> an order of exactly min_tickets is included
- Has no 3rd argument -> no match gives #CALC! instead of "None"

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
