## Approach

1. `=ROUND(orders!C2/orders!D2,2)` works until a row has 0 items: then Excel returns `#DIV/0!`.
2. `IFERROR(value, value_if_error)` returns the value, or the fallback when the value is an error: `=IFERROR(ROUND(orders!C2/orders!D2,2),0)`.
3. Fill down to row 13.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IFERROR(ROUND(orders!C2/orders!D2,2),0)",
  "A3": "=orders!A3",
  "B3": "=IFERROR(ROUND(orders!C3/orders!D3,2),0)",
  "A4": "=orders!A4",
  "B4": "=IFERROR(ROUND(orders!C4/orders!D4,2),0)",
  "A5": "=orders!A5",
  "B5": "=IFERROR(ROUND(orders!C5/orders!D5,2),0)",
  "A6": "=orders!A6",
  "B6": "=IFERROR(ROUND(orders!C6/orders!D6,2),0)",
  "A7": "=orders!A7",
  "B7": "=IFERROR(ROUND(orders!C7/orders!D7,2),0)",
  "A8": "=orders!A8",
  "B8": "=IFERROR(ROUND(orders!C8/orders!D8,2),0)",
  "A9": "=orders!A9",
  "B9": "=IFERROR(ROUND(orders!C9/orders!D9,2),0)",
  "A10": "=orders!A10",
  "B10": "=IFERROR(ROUND(orders!C10/orders!D10,2),0)",
  "A11": "=orders!A11",
  "B11": "=IFERROR(ROUND(orders!C11/orders!D11,2),0)",
  "A12": "=orders!A12",
  "B12": "=IFERROR(ROUND(orders!C12/orders!D12,2),0)",
  "A13": "=orders!A13",
  "B13": "=IFERROR(ROUND(orders!C13/orders!D13,2),0)"
}
```

## Common mistakes

- Divides items by the value -> it is the value divided by the number of items
- Does not catch the error -> a gift-card order (0 items) shows #DIV/0!
- Does not round -> show the value per item to 2 decimals

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
