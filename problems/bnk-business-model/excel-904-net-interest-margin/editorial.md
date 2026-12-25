## Approach

1. Use `SUMIFS` on `kind` to total the interest and the balances.
2. Annualise with `*12/settings!A2`.
3. Compute NIM from the unrounded income, then round once.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=ROUND((SUMIFS(book!D2:D8,book!B2:B8,\"earning_asset\")-SUMIFS(book!D2:D8,book!B2:B8,\"liability\")),1)",
  "B2": "=ROUND((SUMIFS(book!D2:D8,book!B2:B8,\"earning_asset\")-SUMIFS(book!D2:D8,book!B2:B8,\"liability\"))*12/settings!A2/SUMIFS(book!C2:C8,book!B2:B8,\"earning_asset\"),4)",
  "C2": "=ROUND(SUMIFS(book!D2:D8,book!B2:B8,\"earning_asset\")*12/settings!A2/SUMIFS(book!C2:C8,book!B2:B8,\"earning_asset\"),4)",
  "D2": "=ROUND(SUMIFS(book!D2:D8,book!B2:B8,\"liability\")*12/settings!A2/SUMIFS(book!C2:C8,book!B2:B8,\"liability\"),4)"
}
```

## Common mistakes

- Adds the interest paid to the interest received -> interest on deposits is a cost
- Forgets to annualise -> a 3 or 6 month margin looks tiny next to a yearly rate
- Divides by all assets -> buildings and cash earn no interest, NIM uses earning assets

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
