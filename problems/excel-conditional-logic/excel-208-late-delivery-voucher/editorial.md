## Approach

1. Outer test: is the order late? `=IF(orders!G2="Late", …, 0)`.
2. Inner test, only for late orders: `IF(orders!B2="Gold",10,5)`.
3. Together: `=IF(orders!G2="Late",IF(orders!B2="Gold",10,5),0)`, filled down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IF(orders!G2=\"Late\",IF(orders!B2=\"Gold\",10,5),0)",
  "A3": "=orders!A3",
  "B3": "=IF(orders!G3=\"Late\",IF(orders!B3=\"Gold\",10,5),0)",
  "A4": "=orders!A4",
  "B4": "=IF(orders!G4=\"Late\",IF(orders!B4=\"Gold\",10,5),0)",
  "A5": "=orders!A5",
  "B5": "=IF(orders!G5=\"Late\",IF(orders!B5=\"Gold\",10,5),0)",
  "A6": "=orders!A6",
  "B6": "=IF(orders!G6=\"Late\",IF(orders!B6=\"Gold\",10,5),0)",
  "A7": "=orders!A7",
  "B7": "=IF(orders!G7=\"Late\",IF(orders!B7=\"Gold\",10,5),0)",
  "A8": "=orders!A8",
  "B8": "=IF(orders!G8=\"Late\",IF(orders!B8=\"Gold\",10,5),0)",
  "A9": "=orders!A9",
  "B9": "=IF(orders!G9=\"Late\",IF(orders!B9=\"Gold\",10,5),0)",
  "A10": "=orders!A10",
  "B10": "=IF(orders!G10=\"Late\",IF(orders!B10=\"Gold\",10,5),0)",
  "A11": "=orders!A11",
  "B11": "=IF(orders!G11=\"Late\",IF(orders!B11=\"Gold\",10,5),0)",
  "A12": "=orders!A12",
  "B12": "=IF(orders!G12=\"Late\",IF(orders!B12=\"Gold\",10,5),0)",
  "A13": "=orders!A13",
  "B13": "=IF(orders!G13=\"Late\",IF(orders!B13=\"Gold\",10,5),0)"
}
```

## Common mistakes

- Gives a voucher to every order -> only late orders are compensated
- Swaps the amounts -> Gold customers get 10, the others 5
- Tests status <> "Delivered" -> cancelled orders are not late deliveries and get nothing

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
