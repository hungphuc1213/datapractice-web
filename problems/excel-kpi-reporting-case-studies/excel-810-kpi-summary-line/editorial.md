## Approach

1. Totals: `SUM` of the right rows. Q4 = the last three rows of the year.
2. Best month: `MATCH(MAX(monthly!$D$2:$D$13),monthly!$D$2:$D$13,0)` finds the row, `INDEX(monthly!$A$2:$A$13, …)` returns the month (format it as a date).
3. A yearly rate is the ratio of yearly totals: `=ROUND(SUM(orders)/SUM(visitors),4)`.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=SUM(monthly!$D$2:$D$13)",
  "B2": "=SUM(monthly!$D$11:$D$13)",
  "C2": "=INDEX(monthly!$A$2:$A$13,MATCH(MAX(monthly!$D$2:$D$13),monthly!$D$2:$D$13,0))",
  "D2": "=ROUND(SUM(monthly!$C$2:$C$13)/SUM(monthly!$B$2:$B$13),4)"
}
```

## Common mistakes

- Adds rows 2-4 -> those are January-March; Q4 is rows 11-13
- Returns MAX(revenue) -> that is the best revenue, not the month it happened
- Averages the 12 monthly rates -> a quiet month weighs as much as a busy one; divide the yearly totals

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
