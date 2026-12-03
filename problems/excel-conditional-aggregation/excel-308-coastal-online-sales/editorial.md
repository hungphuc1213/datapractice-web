## Approach

1. All criteria of one `SUMIFS` must be TRUE together, so two values of the same column can never match at once.
2. OR = one SUMIFS per value, added: `=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,"North",sales!$D$2:$D$31,"Online",sales!$J$2:$J$31,"No")+SUMIFS(…"East"…)`.
3. Same pattern with `COUNTIFS` for the number of sales.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,\"North\",sales!$D$2:$D$31,\"Online\",sales!$J$2:$J$31,\"No\")+SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,\"East\",sales!$D$2:$D$31,\"Online\",sales!$J$2:$J$31,\"No\")",
  "B2": "=COUNTIFS(sales!$C$2:$C$31,\"North\",sales!$D$2:$D$31,\"Online\",sales!$J$2:$J$31,\"No\")+COUNTIFS(sales!$C$2:$C$31,\"East\",sales!$D$2:$D$31,\"Online\",sales!$J$2:$J$31,\"No\")"
}
```

## Common mistakes

- Puts "North" and "East" as two conditions on the region column -> a sale cannot be in both regions, the result is 0
- Forgets the channel condition -> store sales of the coastal regions are added
- Keeps returned sales -> returned goods are not revenue

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
