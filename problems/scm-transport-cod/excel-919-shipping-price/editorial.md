## Approach

1. `MAX` picks the weight, `ROUNDUP(…,0)` the whole kilos.
2. `MAX(0, kg − base)` avoids a discount for small parcels.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=parcels!A2",
  "B2": "=ROUND(parcels!C2*parcels!D2*parcels!E2/settings!$A$2,2)",
  "C2": "=ROUNDUP(MAX(parcels!B2,B2),0)",
  "D2": "=settings!$C$2+MAX(0,C2-settings!$B$2)*settings!$D$2",
  "A3": "=parcels!A3",
  "B3": "=ROUND(parcels!C3*parcels!D3*parcels!E3/settings!$A$2,2)",
  "C3": "=ROUNDUP(MAX(parcels!B3,B3),0)",
  "D3": "=settings!$C$2+MAX(0,C3-settings!$B$2)*settings!$D$2",
  "A4": "=parcels!A4",
  "B4": "=ROUND(parcels!C4*parcels!D4*parcels!E4/settings!$A$2,2)",
  "C4": "=ROUNDUP(MAX(parcels!B4,B4),0)",
  "D4": "=settings!$C$2+MAX(0,C4-settings!$B$2)*settings!$D$2",
  "A5": "=parcels!A5",
  "B5": "=ROUND(parcels!C5*parcels!D5*parcels!E5/settings!$A$2,2)",
  "C5": "=ROUNDUP(MAX(parcels!B5,B5),0)",
  "D5": "=settings!$C$2+MAX(0,C5-settings!$B$2)*settings!$D$2",
  "A6": "=parcels!A6",
  "B6": "=ROUND(parcels!C6*parcels!D6*parcels!E6/settings!$A$2,2)",
  "C6": "=ROUNDUP(MAX(parcels!B6,B6),0)",
  "D6": "=settings!$C$2+MAX(0,C6-settings!$B$2)*settings!$D$2",
  "A7": "=parcels!A7",
  "B7": "=ROUND(parcels!C7*parcels!D7*parcels!E7/settings!$A$2,2)",
  "C7": "=ROUNDUP(MAX(parcels!B7,B7),0)",
  "D7": "=settings!$C$2+MAX(0,C7-settings!$B$2)*settings!$D$2",
  "A8": "=parcels!A8",
  "B8": "=ROUND(parcels!C8*parcels!D8*parcels!E8/settings!$A$2,2)",
  "C8": "=ROUNDUP(MAX(parcels!B8,B8),0)",
  "D8": "=settings!$C$2+MAX(0,C8-settings!$B$2)*settings!$D$2",
  "A9": "=parcels!A9",
  "B9": "=ROUND(parcels!C9*parcels!D9*parcels!E9/settings!$A$2,2)",
  "C9": "=ROUNDUP(MAX(parcels!B9,B9),0)",
  "D9": "=settings!$C$2+MAX(0,C9-settings!$B$2)*settings!$D$2",
  "A10": "=parcels!A10",
  "B10": "=ROUND(parcels!C10*parcels!D10*parcels!E10/settings!$A$2,2)",
  "C10": "=ROUNDUP(MAX(parcels!B10,B10),0)",
  "D10": "=settings!$C$2+MAX(0,C10-settings!$B$2)*settings!$D$2"
}
```

## Common mistakes

- Charges the weight on the scale -> a big box of pillows fills the van for the price of a letter
- ROUND turns 4.23 kg into 4 -> each started kilo is charged
- Charges the extra price on every kilo, even the ones included

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
