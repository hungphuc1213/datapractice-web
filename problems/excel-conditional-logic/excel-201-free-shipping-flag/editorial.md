## Approach

1. `IF(test, value_if_true, value_if_false)`: `=IF(orders!C2>=settings!$A$2,"Free","Paid")`. Text results go in double quotes.
2. Wrap it in a first test on the status: `=IF(orders!G2="Cancelled","N/A", <the IF above>)`. The first TRUE test wins, so the special case comes first.
3. Add `=orders!A2` in A2 and fill both cells down to row 13: `C2` and `G2` move, `$A$2` stays.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IF(orders!G2=\"Cancelled\",\"N/A\",IF(orders!C2>=settings!$A$2,\"Free\",\"Paid\"))",
  "A3": "=orders!A3",
  "B3": "=IF(orders!G3=\"Cancelled\",\"N/A\",IF(orders!C3>=settings!$A$2,\"Free\",\"Paid\"))",
  "A4": "=orders!A4",
  "B4": "=IF(orders!G4=\"Cancelled\",\"N/A\",IF(orders!C4>=settings!$A$2,\"Free\",\"Paid\"))",
  "A5": "=orders!A5",
  "B5": "=IF(orders!G5=\"Cancelled\",\"N/A\",IF(orders!C5>=settings!$A$2,\"Free\",\"Paid\"))",
  "A6": "=orders!A6",
  "B6": "=IF(orders!G6=\"Cancelled\",\"N/A\",IF(orders!C6>=settings!$A$2,\"Free\",\"Paid\"))",
  "A7": "=orders!A7",
  "B7": "=IF(orders!G7=\"Cancelled\",\"N/A\",IF(orders!C7>=settings!$A$2,\"Free\",\"Paid\"))",
  "A8": "=orders!A8",
  "B8": "=IF(orders!G8=\"Cancelled\",\"N/A\",IF(orders!C8>=settings!$A$2,\"Free\",\"Paid\"))",
  "A9": "=orders!A9",
  "B9": "=IF(orders!G9=\"Cancelled\",\"N/A\",IF(orders!C9>=settings!$A$2,\"Free\",\"Paid\"))",
  "A10": "=orders!A10",
  "B10": "=IF(orders!G10=\"Cancelled\",\"N/A\",IF(orders!C10>=settings!$A$2,\"Free\",\"Paid\"))",
  "A11": "=orders!A11",
  "B11": "=IF(orders!G11=\"Cancelled\",\"N/A\",IF(orders!C11>=settings!$A$2,\"Free\",\"Paid\"))",
  "A12": "=orders!A12",
  "B12": "=IF(orders!G12=\"Cancelled\",\"N/A\",IF(orders!C12>=settings!$A$2,\"Free\",\"Paid\"))",
  "A13": "=orders!A13",
  "B13": "=IF(orders!G13=\"Cancelled\",\"N/A\",IF(orders!C13>=settings!$A$2,\"Free\",\"Paid\"))"
}
```

## Common mistakes

- Uses > instead of >= -> a basket exactly at the threshold must be free
- Writes settings!A2 without $ -> after filling down the threshold points to empty cells and every order looks free
- Does not check the status first -> a cancelled order is not shipped, it must show N/A

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
