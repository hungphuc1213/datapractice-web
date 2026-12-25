## Approach

1. Use the unrounded rate `D/C` in every formula.
2. Divide by the show-up rate, like the yield in production.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=clinics!A2",
  "B2": "=ROUND(clinics!D2/clinics!C2,4)",
  "C2": "=ROUND(clinics!B2*clinics!D2/clinics!C2,1)",
  "D2": "=ROUNDDOWN(clinics!B2/(1-clinics!D2/clinics!C2),0)-clinics!B2",
  "E2": "=ROUND((clinics!B2+D2)*(1-clinics!D2/clinics!C2),1)",
  "F2": "=ROUND(D2*(1-clinics!D2/clinics!C2)*clinics!E2,0)",
  "A3": "=clinics!A3",
  "B3": "=ROUND(clinics!D3/clinics!C3,4)",
  "C3": "=ROUND(clinics!B3*clinics!D3/clinics!C3,1)",
  "D3": "=ROUNDDOWN(clinics!B3/(1-clinics!D3/clinics!C3),0)-clinics!B3",
  "E3": "=ROUND((clinics!B3+D3)*(1-clinics!D3/clinics!C3),1)",
  "F3": "=ROUND(D3*(1-clinics!D3/clinics!C3)*clinics!E3,0)",
  "A4": "=clinics!A4",
  "B4": "=ROUND(clinics!D4/clinics!C4,4)",
  "C4": "=ROUND(clinics!B4*clinics!D4/clinics!C4,1)",
  "D4": "=ROUNDDOWN(clinics!B4/(1-clinics!D4/clinics!C4),0)-clinics!B4",
  "E4": "=ROUND((clinics!B4+D4)*(1-clinics!D4/clinics!C4),1)",
  "F4": "=ROUND(D4*(1-clinics!D4/clinics!C4)*clinics!E4,0)",
  "A5": "=clinics!A5",
  "B5": "=ROUND(clinics!D5/clinics!C5,4)",
  "C5": "=ROUND(clinics!B5*clinics!D5/clinics!C5,1)",
  "D5": "=ROUNDDOWN(clinics!B5/(1-clinics!D5/clinics!C5),0)-clinics!B5",
  "E5": "=ROUND((clinics!B5+D5)*(1-clinics!D5/clinics!C5),1)",
  "F5": "=ROUND(D5*(1-clinics!D5/clinics!C5)*clinics!E5,0)",
  "A6": "=clinics!A6",
  "B6": "=ROUND(clinics!D6/clinics!C6,4)",
  "C6": "=ROUND(clinics!B6*clinics!D6/clinics!C6,1)",
  "D6": "=ROUNDDOWN(clinics!B6/(1-clinics!D6/clinics!C6),0)-clinics!B6",
  "E6": "=ROUND((clinics!B6+D6)*(1-clinics!D6/clinics!C6),1)",
  "F6": "=ROUND(D6*(1-clinics!D6/clinics!C6)*clinics!E6,0)",
  "A7": "=clinics!A7",
  "B7": "=ROUND(clinics!D7/clinics!C7,4)",
  "C7": "=ROUND(clinics!B7*clinics!D7/clinics!C7,1)",
  "D7": "=ROUNDDOWN(clinics!B7/(1-clinics!D7/clinics!C7),0)-clinics!B7",
  "E7": "=ROUND((clinics!B7+D7)*(1-clinics!D7/clinics!C7),1)",
  "F7": "=ROUND(D7*(1-clinics!D7/clinics!C7)*clinics!E7,0)"
}
```

## Common mistakes

- Rounds up, so more patients than slots are expected
- Books only the number of empty slots: the extra patients also stay away sometimes
- Expects every extra patient to come

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
