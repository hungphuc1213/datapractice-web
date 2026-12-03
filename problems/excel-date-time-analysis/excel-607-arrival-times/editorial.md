## Approach

1. 46200.75 means day 46200 at 18:00 (0.75 of a day). `INT` keeps the day, `MOD(x,1)` keeps the time.
2. `HOUR`, `MINUTE`, `SECOND` read the parts of a time: `=HOUR(bookings!G2)`.
3. Reuse C2 in the slot: `=IF(C2>=22,"Night",IF(C2<14,"Early","Standard"))`. Fill B2:D2 down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=bookings!A2",
  "B2": "=INT(bookings!G2)",
  "C2": "=HOUR(bookings!G2)",
  "D2": "=IF(C2>=22,\"Night\",IF(C2<14,\"Early\",\"Standard\"))",
  "A3": "=bookings!A3",
  "B3": "=INT(bookings!G3)",
  "C3": "=HOUR(bookings!G3)",
  "D3": "=IF(C3>=22,\"Night\",IF(C3<14,\"Early\",\"Standard\"))",
  "A4": "=bookings!A4",
  "B4": "=INT(bookings!G4)",
  "C4": "=HOUR(bookings!G4)",
  "D4": "=IF(C4>=22,\"Night\",IF(C4<14,\"Early\",\"Standard\"))",
  "A5": "=bookings!A5",
  "B5": "=INT(bookings!G5)",
  "C5": "=HOUR(bookings!G5)",
  "D5": "=IF(C5>=22,\"Night\",IF(C5<14,\"Early\",\"Standard\"))",
  "A6": "=bookings!A6",
  "B6": "=INT(bookings!G6)",
  "C6": "=HOUR(bookings!G6)",
  "D6": "=IF(C6>=22,\"Night\",IF(C6<14,\"Early\",\"Standard\"))",
  "A7": "=bookings!A7",
  "B7": "=INT(bookings!G7)",
  "C7": "=HOUR(bookings!G7)",
  "D7": "=IF(C7>=22,\"Night\",IF(C7<14,\"Early\",\"Standard\"))",
  "A8": "=bookings!A8",
  "B8": "=INT(bookings!G8)",
  "C8": "=HOUR(bookings!G8)",
  "D8": "=IF(C8>=22,\"Night\",IF(C8<14,\"Early\",\"Standard\"))",
  "A9": "=bookings!A9",
  "B9": "=INT(bookings!G9)",
  "C9": "=HOUR(bookings!G9)",
  "D9": "=IF(C9>=22,\"Night\",IF(C9<14,\"Early\",\"Standard\"))",
  "A10": "=bookings!A10",
  "B10": "=INT(bookings!G10)",
  "C10": "=HOUR(bookings!G10)",
  "D10": "=IF(C10>=22,\"Night\",IF(C10<14,\"Early\",\"Standard\"))",
  "A11": "=bookings!A11",
  "B11": "=INT(bookings!G11)",
  "C11": "=HOUR(bookings!G11)",
  "D11": "=IF(C11>=22,\"Night\",IF(C11<14,\"Early\",\"Standard\"))",
  "A12": "=bookings!A12",
  "B12": "=INT(bookings!G12)",
  "C12": "=HOUR(bookings!G12)",
  "D12": "=IF(C12>=22,\"Night\",IF(C12<14,\"Early\",\"Standard\"))",
  "A13": "=bookings!A13",
  "B13": "=INT(bookings!G13)",
  "C13": "=HOUR(bookings!G13)",
  "D13": "=IF(C13>=22,\"Night\",IF(C13<14,\"Early\",\"Standard\"))",
  "A14": "=bookings!A14",
  "B14": "=INT(bookings!G14)",
  "C14": "=HOUR(bookings!G14)",
  "D14": "=IF(C14>=22,\"Night\",IF(C14<14,\"Early\",\"Standard\"))",
  "A15": "=bookings!A15",
  "B15": "=INT(bookings!G15)",
  "C15": "=HOUR(bookings!G15)",
  "D15": "=IF(C15>=22,\"Night\",IF(C15<14,\"Early\",\"Standard\"))",
  "A16": "=bookings!A16",
  "B16": "=INT(bookings!G16)",
  "C16": "=HOUR(bookings!G16)",
  "D16": "=IF(C16>=22,\"Night\",IF(C16<14,\"Early\",\"Standard\"))"
}
```

## Common mistakes

- Uses ROUND -> an afternoon arrival (time > 12:00) rounds up to the next day; INT drops the time
- Computes MOD(time,1)*24 -> 14:30 becomes 14.5; HOUR returns the whole hour
- Uses > 22 -> an arrival at 22:15 (hour 22) is a night arrival

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
