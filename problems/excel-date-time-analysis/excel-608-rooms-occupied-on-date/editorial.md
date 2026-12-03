## Approach

1. An interval contains D when it starts on or before D and ends after D: two conditions on two columns.
2. `=COUNTIFS(bookings!$C$2:$C$16,"<="&$A2,bookings!$D$2:$D$16,">"&$A2,bookings!$F$2:$F$16,"Confirmed")`.
3. Fill down to row 5; each row reads its own date in column A.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "B2": "=COUNTIFS(bookings!$C$2:$C$16,\"<=\"&$A2,bookings!$D$2:$D$16,\">\"&$A2,bookings!$F$2:$F$16,\"Confirmed\")",
  "B3": "=COUNTIFS(bookings!$C$2:$C$16,\"<=\"&$A3,bookings!$D$2:$D$16,\">\"&$A3,bookings!$F$2:$F$16,\"Confirmed\")",
  "B4": "=COUNTIFS(bookings!$C$2:$C$16,\"<=\"&$A4,bookings!$D$2:$D$16,\">\"&$A4,bookings!$F$2:$F$16,\"Confirmed\")",
  "B5": "=COUNTIFS(bookings!$C$2:$C$16,\"<=\"&$A5,bookings!$D$2:$D$16,\">\"&$A5,bookings!$F$2:$F$16,\"Confirmed\")"
}
```

## Common mistakes

- Uses "<"&date for check_in -> guests arriving that day sleep there too
- Uses ">="&date for check_out -> guests leaving that day do not sleep there
- Counts cancelled bookings -> their rooms are empty

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
