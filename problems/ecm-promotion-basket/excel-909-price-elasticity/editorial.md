## Approach

1. `AVERAGE(B2:C2)` is the midpoint.
2. Elasticity −2: a price 1% lower sells about 2% more.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=tests!A2",
  "B2": "=ROUND((tests!C2-tests!B2)/AVERAGE(tests!B2:C2),4)",
  "C2": "=ROUND((tests!E2-tests!D2)/AVERAGE(tests!D2:E2),4)",
  "D2": "=ROUND(C2/B2,2)",
  "E2": "=IF(ABS(D2)>1,\"Elastic\",\"Inelastic\")",
  "A3": "=tests!A3",
  "B3": "=ROUND((tests!C3-tests!B3)/AVERAGE(tests!B3:C3),4)",
  "C3": "=ROUND((tests!E3-tests!D3)/AVERAGE(tests!D3:E3),4)",
  "D3": "=ROUND(C3/B3,2)",
  "E3": "=IF(ABS(D3)>1,\"Elastic\",\"Inelastic\")",
  "A4": "=tests!A4",
  "B4": "=ROUND((tests!C4-tests!B4)/AVERAGE(tests!B4:C4),4)",
  "C4": "=ROUND((tests!E4-tests!D4)/AVERAGE(tests!D4:E4),4)",
  "D4": "=ROUND(C4/B4,2)",
  "E4": "=IF(ABS(D4)>1,\"Elastic\",\"Inelastic\")",
  "A5": "=tests!A5",
  "B5": "=ROUND((tests!C5-tests!B5)/AVERAGE(tests!B5:C5),4)",
  "C5": "=ROUND((tests!E5-tests!D5)/AVERAGE(tests!D5:E5),4)",
  "D5": "=ROUND(C5/B5,2)",
  "E5": "=IF(ABS(D5)>1,\"Elastic\",\"Inelastic\")",
  "A6": "=tests!A6",
  "B6": "=ROUND((tests!C6-tests!B6)/AVERAGE(tests!B6:C6),4)",
  "C6": "=ROUND((tests!E6-tests!D6)/AVERAGE(tests!D6:E6),4)",
  "D6": "=ROUND(C6/B6,2)",
  "E6": "=IF(ABS(D6)>1,\"Elastic\",\"Inelastic\")",
  "A7": "=tests!A7",
  "B7": "=ROUND((tests!C7-tests!B7)/AVERAGE(tests!B7:C7),4)",
  "C7": "=ROUND((tests!E7-tests!D7)/AVERAGE(tests!D7:E7),4)",
  "D7": "=ROUND(C7/B7,2)",
  "E7": "=IF(ABS(D7)>1,\"Elastic\",\"Inelastic\")"
}
```

## Common mistakes

- Divides by the old value -> going down and back up gives two different elasticities
- Divides price by units
- Elasticity is normally negative -> without ABS nothing is ever elastic

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
