## Approach

1. Overlap of two periods = (earlier end) − (later start), and 0 if that is negative.
2. The month runs from `settings!$C$2` to `EOMONTH(settings!$C$2,0)+1` (exclusive end, like check_out).
3. `=MAX(0,MIN(bookings!D2,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C2,settings!$C$2))`, then revenue = `B2*bookings!E2`.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=bookings!A2",
  "B2": "=MAX(0,MIN(bookings!D2,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C2,settings!$C$2))",
  "C2": "=B2*bookings!E2",
  "A3": "=bookings!A3",
  "B3": "=MAX(0,MIN(bookings!D3,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C3,settings!$C$2))",
  "C3": "=B3*bookings!E3",
  "A4": "=bookings!A4",
  "B4": "=MAX(0,MIN(bookings!D4,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C4,settings!$C$2))",
  "C4": "=B4*bookings!E4",
  "A5": "=bookings!A5",
  "B5": "=MAX(0,MIN(bookings!D5,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C5,settings!$C$2))",
  "C5": "=B5*bookings!E5",
  "A6": "=bookings!A6",
  "B6": "=MAX(0,MIN(bookings!D6,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C6,settings!$C$2))",
  "C6": "=B6*bookings!E6",
  "A7": "=bookings!A7",
  "B7": "=MAX(0,MIN(bookings!D7,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C7,settings!$C$2))",
  "C7": "=B7*bookings!E7",
  "A8": "=bookings!A8",
  "B8": "=MAX(0,MIN(bookings!D8,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C8,settings!$C$2))",
  "C8": "=B8*bookings!E8",
  "A9": "=bookings!A9",
  "B9": "=MAX(0,MIN(bookings!D9,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C9,settings!$C$2))",
  "C9": "=B9*bookings!E9",
  "A10": "=bookings!A10",
  "B10": "=MAX(0,MIN(bookings!D10,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C10,settings!$C$2))",
  "C10": "=B10*bookings!E10",
  "A11": "=bookings!A11",
  "B11": "=MAX(0,MIN(bookings!D11,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C11,settings!$C$2))",
  "C11": "=B11*bookings!E11",
  "A12": "=bookings!A12",
  "B12": "=MAX(0,MIN(bookings!D12,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C12,settings!$C$2))",
  "C12": "=B12*bookings!E12",
  "A13": "=bookings!A13",
  "B13": "=MAX(0,MIN(bookings!D13,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C13,settings!$C$2))",
  "C13": "=B13*bookings!E13",
  "A14": "=bookings!A14",
  "B14": "=MAX(0,MIN(bookings!D14,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C14,settings!$C$2))",
  "C14": "=B14*bookings!E14",
  "A15": "=bookings!A15",
  "B15": "=MAX(0,MIN(bookings!D15,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C15,settings!$C$2))",
  "C15": "=B15*bookings!E15",
  "A16": "=bookings!A16",
  "B16": "=MAX(0,MIN(bookings!D16,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C16,settings!$C$2))",
  "C16": "=B16*bookings!E16"
}
```

## Common mistakes

- Starts counting at check_in -> nights before the 1st of the month are counted
- Clips at EOMONTH without +1 -> the night of the last day of the month is lost
- Has no MAX(0, …) -> stays outside the month give negative nights

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
