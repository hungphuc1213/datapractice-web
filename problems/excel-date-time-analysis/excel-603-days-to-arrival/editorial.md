## Approach

1. `TODAY()` changes every day, so a report based on it cannot be checked again. Use the report date cell.
2. `=bookings!C2-settings!$A$2` gives the days until arrival (negative if already arrived).
3. Bucket with nested IF, special case first: `=IF(B2<0,"Past",IF(B2<=7,"This week","Later"))`.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=bookings!A2",
  "B2": "=bookings!C2-settings!$A$2",
  "C2": "=IF(B2<0,\"Past\",IF(B2<=7,\"This week\",\"Later\"))",
  "A3": "=bookings!A3",
  "B3": "=bookings!C3-settings!$A$2",
  "C3": "=IF(B3<0,\"Past\",IF(B3<=7,\"This week\",\"Later\"))",
  "A4": "=bookings!A4",
  "B4": "=bookings!C4-settings!$A$2",
  "C4": "=IF(B4<0,\"Past\",IF(B4<=7,\"This week\",\"Later\"))",
  "A5": "=bookings!A5",
  "B5": "=bookings!C5-settings!$A$2",
  "C5": "=IF(B5<0,\"Past\",IF(B5<=7,\"This week\",\"Later\"))",
  "A6": "=bookings!A6",
  "B6": "=bookings!C6-settings!$A$2",
  "C6": "=IF(B6<0,\"Past\",IF(B6<=7,\"This week\",\"Later\"))",
  "A7": "=bookings!A7",
  "B7": "=bookings!C7-settings!$A$2",
  "C7": "=IF(B7<0,\"Past\",IF(B7<=7,\"This week\",\"Later\"))",
  "A8": "=bookings!A8",
  "B8": "=bookings!C8-settings!$A$2",
  "C8": "=IF(B8<0,\"Past\",IF(B8<=7,\"This week\",\"Later\"))",
  "A9": "=bookings!A9",
  "B9": "=bookings!C9-settings!$A$2",
  "C9": "=IF(B9<0,\"Past\",IF(B9<=7,\"This week\",\"Later\"))",
  "A10": "=bookings!A10",
  "B10": "=bookings!C10-settings!$A$2",
  "C10": "=IF(B10<0,\"Past\",IF(B10<=7,\"This week\",\"Later\"))",
  "A11": "=bookings!A11",
  "B11": "=bookings!C11-settings!$A$2",
  "C11": "=IF(B11<0,\"Past\",IF(B11<=7,\"This week\",\"Later\"))",
  "A12": "=bookings!A12",
  "B12": "=bookings!C12-settings!$A$2",
  "C12": "=IF(B12<0,\"Past\",IF(B12<=7,\"This week\",\"Later\"))",
  "A13": "=bookings!A13",
  "B13": "=bookings!C13-settings!$A$2",
  "C13": "=IF(B13<0,\"Past\",IF(B13<=7,\"This week\",\"Later\"))",
  "A14": "=bookings!A14",
  "B14": "=bookings!C14-settings!$A$2",
  "C14": "=IF(B14<0,\"Past\",IF(B14<=7,\"This week\",\"Later\"))",
  "A15": "=bookings!A15",
  "B15": "=bookings!C15-settings!$A$2",
  "C15": "=IF(B15<0,\"Past\",IF(B15<=7,\"This week\",\"Later\"))",
  "A16": "=bookings!A16",
  "B16": "=bookings!C16-settings!$A$2",
  "C16": "=IF(B16<0,\"Past\",IF(B16<=7,\"This week\",\"Later\"))"
}
```

## Common mistakes

- Writes settings!A2 without $ -> below row 2 the report date is an empty cell (0) and the days are huge
- Uses < 7 -> an arrival exactly 7 days after the report date is still this week
- Tests <= 7 first -> negative values are <= 7 too, so past arrivals become "This week"

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
