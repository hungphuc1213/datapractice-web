## Approach

1. Adding or subtracting a number of days moves a date: `=bookings!C2-settings!$B$2`.
2. `EOMONTH(date, n)` = last day of the month n months later: n = 0 this month, 1 next month.
3. `=EOMONTH(bookings!D2,1)`; format B and C as dates and fill down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=bookings!A2",
  "B2": "=bookings!C2-settings!$B$2",
  "C2": "=EOMONTH(bookings!D2,1)",
  "A3": "=bookings!A3",
  "B3": "=bookings!C3-settings!$B$2",
  "C3": "=EOMONTH(bookings!D3,1)",
  "A4": "=bookings!A4",
  "B4": "=bookings!C4-settings!$B$2",
  "C4": "=EOMONTH(bookings!D4,1)",
  "A5": "=bookings!A5",
  "B5": "=bookings!C5-settings!$B$2",
  "C5": "=EOMONTH(bookings!D5,1)",
  "A6": "=bookings!A6",
  "B6": "=bookings!C6-settings!$B$2",
  "C6": "=EOMONTH(bookings!D6,1)",
  "A7": "=bookings!A7",
  "B7": "=bookings!C7-settings!$B$2",
  "C7": "=EOMONTH(bookings!D7,1)",
  "A8": "=bookings!A8",
  "B8": "=bookings!C8-settings!$B$2",
  "C8": "=EOMONTH(bookings!D8,1)",
  "A9": "=bookings!A9",
  "B9": "=bookings!C9-settings!$B$2",
  "C9": "=EOMONTH(bookings!D9,1)",
  "A10": "=bookings!A10",
  "B10": "=bookings!C10-settings!$B$2",
  "C10": "=EOMONTH(bookings!D10,1)",
  "A11": "=bookings!A11",
  "B11": "=bookings!C11-settings!$B$2",
  "C11": "=EOMONTH(bookings!D11,1)",
  "A12": "=bookings!A12",
  "B12": "=bookings!C12-settings!$B$2",
  "C12": "=EOMONTH(bookings!D12,1)",
  "A13": "=bookings!A13",
  "B13": "=bookings!C13-settings!$B$2",
  "C13": "=EOMONTH(bookings!D13,1)",
  "A14": "=bookings!A14",
  "B14": "=bookings!C14-settings!$B$2",
  "C14": "=EOMONTH(bookings!D14,1)",
  "A15": "=bookings!A15",
  "B15": "=bookings!C15-settings!$B$2",
  "C15": "=EOMONTH(bookings!D15,1)",
  "A16": "=bookings!A16",
  "B16": "=bookings!C16-settings!$B$2",
  "C16": "=EOMONTH(bookings!D16,1)"
}
```

## Common mistakes

- Adds cancel_days -> the deadline is BEFORE the arrival
- Uses EOMONTH(check_out,0) -> that is the end of the check-out month; the invoice is due at the end of the NEXT month
- Starts from check_in -> stays that cross a month end are invoiced from the check-out month

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
