## Approach

1. Answer row 2 is February: `=monthly!A3` and `=ROUND(monthly!D3/monthly!D2-1,4)`.
2. Both references are relative, so filled down they become D4/D3, D5/D4…
3. A negative growth is a decline: −0.05 = −5%.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=monthly!A3",
  "A3": "=monthly!A4",
  "A4": "=monthly!A5",
  "A5": "=monthly!A6",
  "A6": "=monthly!A7",
  "A7": "=monthly!A8",
  "A8": "=monthly!A9",
  "A9": "=monthly!A10",
  "A10": "=monthly!A11",
  "A11": "=monthly!A12",
  "A12": "=monthly!A13",
  "B2": "=ROUND(monthly!D3/monthly!D2-1,4)",
  "B3": "=ROUND(monthly!D4/monthly!D3-1,4)",
  "B4": "=ROUND(monthly!D5/monthly!D4-1,4)",
  "B5": "=ROUND(monthly!D6/monthly!D5-1,4)",
  "B6": "=ROUND(monthly!D7/monthly!D6-1,4)",
  "B7": "=ROUND(monthly!D8/monthly!D7-1,4)",
  "B8": "=ROUND(monthly!D9/monthly!D8-1,4)",
  "B9": "=ROUND(monthly!D10/monthly!D9-1,4)",
  "B10": "=ROUND(monthly!D11/monthly!D10-1,4)",
  "B11": "=ROUND(monthly!D12/monthly!D11-1,4)",
  "B12": "=ROUND(monthly!D13/monthly!D12-1,4)"
}
```

## Common mistakes

- Divides the change by the current month -> growth is measured against the previous month
- Anchors the previous month ($D$2) -> every month is compared with January
- Rounds to 2 decimals -> a growth of 3.47% (0.0347) needs 4 decimals

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
