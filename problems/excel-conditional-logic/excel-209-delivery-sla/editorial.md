## Approach

1. First level: `IF(orders!I2<=orders!H2,"On time", …)`.
2. In the "else" part only late orders remain: `IF(orders!I2-orders!H2<=10,"Slightly late","Late")`.
3. Combine, fill down, and check one row by hand: promised 40, actual 50 -> delay 10 -> Slightly late.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IF(orders!I2<=orders!H2,\"On time\",IF(orders!I2-orders!H2<=10,\"Slightly late\",\"Late\"))",
  "A3": "=orders!A3",
  "B3": "=IF(orders!I3<=orders!H3,\"On time\",IF(orders!I3-orders!H3<=10,\"Slightly late\",\"Late\"))",
  "A4": "=orders!A4",
  "B4": "=IF(orders!I4<=orders!H4,\"On time\",IF(orders!I4-orders!H4<=10,\"Slightly late\",\"Late\"))",
  "A5": "=orders!A5",
  "B5": "=IF(orders!I5<=orders!H5,\"On time\",IF(orders!I5-orders!H5<=10,\"Slightly late\",\"Late\"))",
  "A6": "=orders!A6",
  "B6": "=IF(orders!I6<=orders!H6,\"On time\",IF(orders!I6-orders!H6<=10,\"Slightly late\",\"Late\"))",
  "A7": "=orders!A7",
  "B7": "=IF(orders!I7<=orders!H7,\"On time\",IF(orders!I7-orders!H7<=10,\"Slightly late\",\"Late\"))",
  "A8": "=orders!A8",
  "B8": "=IF(orders!I8<=orders!H8,\"On time\",IF(orders!I8-orders!H8<=10,\"Slightly late\",\"Late\"))",
  "A9": "=orders!A9",
  "B9": "=IF(orders!I9<=orders!H9,\"On time\",IF(orders!I9-orders!H9<=10,\"Slightly late\",\"Late\"))",
  "A10": "=orders!A10",
  "B10": "=IF(orders!I10<=orders!H10,\"On time\",IF(orders!I10-orders!H10<=10,\"Slightly late\",\"Late\"))",
  "A11": "=orders!A11",
  "B11": "=IF(orders!I11<=orders!H11,\"On time\",IF(orders!I11-orders!H11<=10,\"Slightly late\",\"Late\"))",
  "A12": "=orders!A12",
  "B12": "=IF(orders!I12<=orders!H12,\"On time\",IF(orders!I12-orders!H12<=10,\"Slightly late\",\"Late\"))",
  "A13": "=orders!A13",
  "B13": "=IF(orders!I13<=orders!H13,\"On time\",IF(orders!I13-orders!H13<=10,\"Slightly late\",\"Late\"))"
}
```

## Common mistakes

- Uses actual < promised -> arriving exactly at the promised minute is on time
- Uses delay < 10 -> a delay of exactly 10 minutes is still slightly late
- Computes promised − actual -> for a late order that delay is negative, so every late order looks slightly late

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
