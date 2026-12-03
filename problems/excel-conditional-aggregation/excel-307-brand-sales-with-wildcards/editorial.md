## Approach

1. In SUMIFS/COUNTIFS criteria, `*` means "any characters" and `?` means "one character": `"NOVA-*"` matches NOVA-1042.
2. Join the wildcard to the cell: `=SUMIFS(sales!$H$2:$H$31,sales!$F$2:$F$31,settings!$D$2&"*",sales!$J$2:$J$31,"No")`.
3. Same criteria in `COUNTIFS` for the number of sales.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=SUMIFS(sales!$H$2:$H$31,sales!$F$2:$F$31,settings!$D$2&\"*\",sales!$J$2:$J$31,\"No\")",
  "B2": "=COUNTIFS(sales!$F$2:$F$31,settings!$D$2&\"*\",sales!$J$2:$J$31,\"No\")"
}
```

## Common mistakes

- Compares the SKU with the prefix exactly -> no SKU equals NOVA-, add the wildcard *
- Types "NOVA-*" -> the brand to analyse is the one in settings!D2 and changes from one test to another
- Keeps returned sales -> returned goods are not revenue

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
