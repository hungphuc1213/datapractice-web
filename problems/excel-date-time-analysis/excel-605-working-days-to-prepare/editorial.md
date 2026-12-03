## Approach

1. `NETWORKDAYS(start, end)` counts Monday-Friday between two dates, both included.
2. The optional 3rd argument is a range of days off to exclude too.
3. `=NETWORKDAYS(bookings!B2,bookings!C2,holidays!$A$2:$A$6)`, filled down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=bookings!A2",
  "B2": "=NETWORKDAYS(bookings!B2,bookings!C2,holidays!$A$2:$A$6)",
  "A3": "=bookings!A3",
  "B3": "=NETWORKDAYS(bookings!B3,bookings!C3,holidays!$A$2:$A$6)",
  "A4": "=bookings!A4",
  "B4": "=NETWORKDAYS(bookings!B4,bookings!C4,holidays!$A$2:$A$6)",
  "A5": "=bookings!A5",
  "B5": "=NETWORKDAYS(bookings!B5,bookings!C5,holidays!$A$2:$A$6)",
  "A6": "=bookings!A6",
  "B6": "=NETWORKDAYS(bookings!B6,bookings!C6,holidays!$A$2:$A$6)",
  "A7": "=bookings!A7",
  "B7": "=NETWORKDAYS(bookings!B7,bookings!C7,holidays!$A$2:$A$6)",
  "A8": "=bookings!A8",
  "B8": "=NETWORKDAYS(bookings!B8,bookings!C8,holidays!$A$2:$A$6)",
  "A9": "=bookings!A9",
  "B9": "=NETWORKDAYS(bookings!B9,bookings!C9,holidays!$A$2:$A$6)",
  "A10": "=bookings!A10",
  "B10": "=NETWORKDAYS(bookings!B10,bookings!C10,holidays!$A$2:$A$6)",
  "A11": "=bookings!A11",
  "B11": "=NETWORKDAYS(bookings!B11,bookings!C11,holidays!$A$2:$A$6)",
  "A12": "=bookings!A12",
  "B12": "=NETWORKDAYS(bookings!B12,bookings!C12,holidays!$A$2:$A$6)",
  "A13": "=bookings!A13",
  "B13": "=NETWORKDAYS(bookings!B13,bookings!C13,holidays!$A$2:$A$6)",
  "A14": "=bookings!A14",
  "B14": "=NETWORKDAYS(bookings!B14,bookings!C14,holidays!$A$2:$A$6)",
  "A15": "=bookings!A15",
  "B15": "=NETWORKDAYS(bookings!B15,bookings!C15,holidays!$A$2:$A$6)",
  "A16": "=bookings!A16",
  "B16": "=NETWORKDAYS(bookings!B16,bookings!C16,holidays!$A$2:$A$6)"
}
```

## Common mistakes

- Subtracts the dates -> that counts calendar days, weekends included
- Omits the holiday list -> days off are counted as working days
- Uses a relative holiday range -> filled down it slides to A3:A7… and forgets the first days off

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
