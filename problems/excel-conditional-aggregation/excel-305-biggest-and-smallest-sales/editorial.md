## Approach

1. `MAXIFS` and `MINIFS` work like `SUMIFS`: `=MAXIFS(sales!$H$2:$H$31,sales!$E$2:$E$31,$A2,sales!$J$2:$J$31,"No")`.
2. A number condition on the revenue itself: `sales!$H$2:$H$31,">="&settings!$C$2` inside `COUNTIFS`.
3. Fill B2:D2 down to row 4.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "B2": "=MAXIFS(sales!$H$2:$H$31,sales!$E$2:$E$31,$A2,sales!$J$2:$J$31,\"No\")",
  "C2": "=MINIFS(sales!$H$2:$H$31,sales!$E$2:$E$31,$A2,sales!$J$2:$J$31,\"No\")",
  "D2": "=COUNTIFS(sales!$E$2:$E$31,$A2,sales!$H$2:$H$31,\">=\"&settings!$C$2,sales!$J$2:$J$31,\"No\")",
  "B3": "=MAXIFS(sales!$H$2:$H$31,sales!$E$2:$E$31,$A3,sales!$J$2:$J$31,\"No\")",
  "C3": "=MINIFS(sales!$H$2:$H$31,sales!$E$2:$E$31,$A3,sales!$J$2:$J$31,\"No\")",
  "D3": "=COUNTIFS(sales!$E$2:$E$31,$A3,sales!$H$2:$H$31,\">=\"&settings!$C$2,sales!$J$2:$J$31,\"No\")",
  "B4": "=MAXIFS(sales!$H$2:$H$31,sales!$E$2:$E$31,$A4,sales!$J$2:$J$31,\"No\")",
  "C4": "=MINIFS(sales!$H$2:$H$31,sales!$E$2:$E$31,$A4,sales!$J$2:$J$31,\"No\")",
  "D4": "=COUNTIFS(sales!$E$2:$E$31,$A4,sales!$H$2:$H$31,\">=\"&settings!$C$2,sales!$J$2:$J$31,\"No\")"
}
```

## Common mistakes

- Uses MAX over the whole sheet -> the maximum must be per product line (MAXIFS)
- Does not exclude returns in MINIFS -> a small returned sale becomes the minimum
- Uses ">"&big_sale_min -> a sale exactly at the threshold is a big sale

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
