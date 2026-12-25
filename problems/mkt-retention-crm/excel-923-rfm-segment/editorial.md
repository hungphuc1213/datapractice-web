## Approach

1. Date − date gives days in Excel.
2. Two questions, four answers: nest one `IF` in each branch.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=customers!A2",
  "B2": "=settings!$A$2-customers!B2",
  "C2": "=ROUND(customers!D2/customers!C2,1)",
  "D2": "=IF(B2<=settings!$B$2,IF(customers!C2>=settings!$C$2,\"Champion\",\"Active\"),IF(customers!C2>=settings!$C$2,\"At risk\",\"Lost\"))",
  "A3": "=customers!A3",
  "B3": "=settings!$A$2-customers!B3",
  "C3": "=ROUND(customers!D3/customers!C3,1)",
  "D3": "=IF(B3<=settings!$B$2,IF(customers!C3>=settings!$C$2,\"Champion\",\"Active\"),IF(customers!C3>=settings!$C$2,\"At risk\",\"Lost\"))",
  "A4": "=customers!A4",
  "B4": "=settings!$A$2-customers!B4",
  "C4": "=ROUND(customers!D4/customers!C4,1)",
  "D4": "=IF(B4<=settings!$B$2,IF(customers!C4>=settings!$C$2,\"Champion\",\"Active\"),IF(customers!C4>=settings!$C$2,\"At risk\",\"Lost\"))",
  "A5": "=customers!A5",
  "B5": "=settings!$A$2-customers!B5",
  "C5": "=ROUND(customers!D5/customers!C5,1)",
  "D5": "=IF(B5<=settings!$B$2,IF(customers!C5>=settings!$C$2,\"Champion\",\"Active\"),IF(customers!C5>=settings!$C$2,\"At risk\",\"Lost\"))",
  "A6": "=customers!A6",
  "B6": "=settings!$A$2-customers!B6",
  "C6": "=ROUND(customers!D6/customers!C6,1)",
  "D6": "=IF(B6<=settings!$B$2,IF(customers!C6>=settings!$C$2,\"Champion\",\"Active\"),IF(customers!C6>=settings!$C$2,\"At risk\",\"Lost\"))",
  "A7": "=customers!A7",
  "B7": "=settings!$A$2-customers!B7",
  "C7": "=ROUND(customers!D7/customers!C7,1)",
  "D7": "=IF(B7<=settings!$B$2,IF(customers!C7>=settings!$C$2,\"Champion\",\"Active\"),IF(customers!C7>=settings!$C$2,\"At risk\",\"Lost\"))",
  "A8": "=customers!A8",
  "B8": "=settings!$A$2-customers!B8",
  "C8": "=ROUND(customers!D8/customers!C8,1)",
  "D8": "=IF(B8<=settings!$B$2,IF(customers!C8>=settings!$C$2,\"Champion\",\"Active\"),IF(customers!C8>=settings!$C$2,\"At risk\",\"Lost\"))",
  "A9": "=customers!A9",
  "B9": "=settings!$A$2-customers!B9",
  "C9": "=ROUND(customers!D9/customers!C9,1)",
  "D9": "=IF(B9<=settings!$B$2,IF(customers!C9>=settings!$C$2,\"Champion\",\"Active\"),IF(customers!C9>=settings!$C$2,\"At risk\",\"Lost\"))"
}
```

## Common mistakes

- Uses < instead of <= -> a customer at exactly the limit falls out
- Uses > for the orders -> five orders are not loyal
- Calls every silent customer lost -> the most valuable list is missing

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
