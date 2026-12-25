## Approach

1. `PMT(rate, 12, principal)` returns a negative number: put a minus sign in front.
2. Row 2 opens with the loan amount, row 3 with `E2`.
3. Rounding every month leaves a small rest: the last payment absorbs it.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=1",
  "B2": "=ROUND(-PMT(loan!$B$2/12,12,loan!$A$2),0)",
  "C2": "=ROUND(loan!$A$2*loan!$B$2/12,0)",
  "D2": "=B2-C2",
  "E2": "=loan!$A$2-D2",
  "A3": "=A2+1",
  "B3": "=ROUND(-PMT(loan!$B$2/12,12,loan!$A$2),0)",
  "C3": "=ROUND(E2*loan!$B$2/12,0)",
  "D3": "=B3-C3",
  "E3": "=E2-D3",
  "A4": "=A3+1",
  "B4": "=ROUND(-PMT(loan!$B$2/12,12,loan!$A$2),0)",
  "C4": "=ROUND(E3*loan!$B$2/12,0)",
  "D4": "=B4-C4",
  "E4": "=E3-D4",
  "A5": "=A4+1",
  "B5": "=ROUND(-PMT(loan!$B$2/12,12,loan!$A$2),0)",
  "C5": "=ROUND(E4*loan!$B$2/12,0)",
  "D5": "=B5-C5",
  "E5": "=E4-D5",
  "A6": "=A5+1",
  "B6": "=ROUND(-PMT(loan!$B$2/12,12,loan!$A$2),0)",
  "C6": "=ROUND(E5*loan!$B$2/12,0)",
  "D6": "=B6-C6",
  "E6": "=E5-D6",
  "A7": "=A6+1",
  "B7": "=ROUND(-PMT(loan!$B$2/12,12,loan!$A$2),0)",
  "C7": "=ROUND(E6*loan!$B$2/12,0)",
  "D7": "=B7-C7",
  "E7": "=E6-D7",
  "A8": "=A7+1",
  "B8": "=ROUND(-PMT(loan!$B$2/12,12,loan!$A$2),0)",
  "C8": "=ROUND(E7*loan!$B$2/12,0)",
  "D8": "=B8-C8",
  "E8": "=E7-D8",
  "A9": "=A8+1",
  "B9": "=ROUND(-PMT(loan!$B$2/12,12,loan!$A$2),0)",
  "C9": "=ROUND(E8*loan!$B$2/12,0)",
  "D9": "=B9-C9",
  "E9": "=E8-D9",
  "A10": "=A9+1",
  "B10": "=ROUND(-PMT(loan!$B$2/12,12,loan!$A$2),0)",
  "C10": "=ROUND(E9*loan!$B$2/12,0)",
  "D10": "=B10-C10",
  "E10": "=E9-D10",
  "A11": "=A10+1",
  "B11": "=ROUND(-PMT(loan!$B$2/12,12,loan!$A$2),0)",
  "C11": "=ROUND(E10*loan!$B$2/12,0)",
  "D11": "=B11-C11",
  "E11": "=E10-D11",
  "A12": "=A11+1",
  "B12": "=ROUND(-PMT(loan!$B$2/12,12,loan!$A$2),0)",
  "C12": "=ROUND(E11*loan!$B$2/12,0)",
  "D12": "=B12-C12",
  "E12": "=E11-D12",
  "A13": "=A12+1",
  "B13": "=E12+C13",
  "C13": "=ROUND(E12*loan!$B$2/12,0)",
  "D13": "=B13-C13",
  "E13": "=E12-D13"
}
```

## Common mistakes

- Uses the yearly rate every month -> the customer pays twelve times too much interest
- Computes interest on the original loan every month -> the borrower pays for money already returned
- Repeats the same payment in month 12 -> rounding leaves a few dong open

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
