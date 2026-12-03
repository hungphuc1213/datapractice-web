## Approach

1. `COUNTBLANK(range)` counts empty cells: `COUNTBLANK(orders!C2:E2)>0` is TRUE when a required field is missing.
2. Nest the checks in the right order: `=IF(COUNTBLANK(orders!C2:E2)>0,"Incomplete",IF(orders!C2<=0,"Invalid","OK"))`.
3. Fill down: `C2:E2` becomes `C3:E3`… (relative), one row checked at a time.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IF(COUNTBLANK(orders!C2:E2)>0,\"Incomplete\",IF(orders!C2<=0,\"Invalid\",\"OK\"))",
  "A3": "=orders!A3",
  "B3": "=IF(COUNTBLANK(orders!C3:E3)>0,\"Incomplete\",IF(orders!C3<=0,\"Invalid\",\"OK\"))",
  "A4": "=orders!A4",
  "B4": "=IF(COUNTBLANK(orders!C4:E4)>0,\"Incomplete\",IF(orders!C4<=0,\"Invalid\",\"OK\"))",
  "A5": "=orders!A5",
  "B5": "=IF(COUNTBLANK(orders!C5:E5)>0,\"Incomplete\",IF(orders!C5<=0,\"Invalid\",\"OK\"))",
  "A6": "=orders!A6",
  "B6": "=IF(COUNTBLANK(orders!C6:E6)>0,\"Incomplete\",IF(orders!C6<=0,\"Invalid\",\"OK\"))",
  "A7": "=orders!A7",
  "B7": "=IF(COUNTBLANK(orders!C7:E7)>0,\"Incomplete\",IF(orders!C7<=0,\"Invalid\",\"OK\"))",
  "A8": "=orders!A8",
  "B8": "=IF(COUNTBLANK(orders!C8:E8)>0,\"Incomplete\",IF(orders!C8<=0,\"Invalid\",\"OK\"))",
  "A9": "=orders!A9",
  "B9": "=IF(COUNTBLANK(orders!C9:E9)>0,\"Incomplete\",IF(orders!C9<=0,\"Invalid\",\"OK\"))",
  "A10": "=orders!A10",
  "B10": "=IF(COUNTBLANK(orders!C10:E10)>0,\"Incomplete\",IF(orders!C10<=0,\"Invalid\",\"OK\"))",
  "A11": "=orders!A11",
  "B11": "=IF(COUNTBLANK(orders!C11:E11)>0,\"Incomplete\",IF(orders!C11<=0,\"Invalid\",\"OK\"))",
  "A12": "=orders!A12",
  "B12": "=IF(COUNTBLANK(orders!C12:E12)>0,\"Incomplete\",IF(orders!C12<=0,\"Invalid\",\"OK\"))",
  "A13": "=orders!A13",
  "B13": "=IF(COUNTBLANK(orders!C13:E13)>0,\"Incomplete\",IF(orders!C13<=0,\"Invalid\",\"OK\"))"
}
```

## Common mistakes

- Never checks for blanks -> a missing distance is reported as "OK"
- Uses value < 0 -> a basket of 0 USD is not a valid order either
- Tests the value before the blanks -> a blank value counts as 0 and is reported "Invalid" instead of "Incomplete"

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
