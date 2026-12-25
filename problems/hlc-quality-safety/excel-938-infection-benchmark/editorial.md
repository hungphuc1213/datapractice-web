## Approach

1. Expected = patient days × benchmark / 1,000.
2. Check the small wards before the ratio.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=wards!A2",
  "B2": "=ROUND(wards!C2/wards!B2*1000,2)",
  "C2": "=ROUND(wards!B2*wards!D2/1000,1)",
  "D2": "=ROUND(wards!C2/(wards!B2*wards!D2/1000),2)",
  "E2": "=ROUND(MAX(0,wards!C2-wards!B2*wards!D2/1000),1)",
  "F2": "=IF(C2<3,\"Too few cases\",IF(D2>1.25,\"Investigate\",IF(D2<0.75,\"Learn from this ward\",\"As expected\")))",
  "A3": "=wards!A3",
  "B3": "=ROUND(wards!C3/wards!B3*1000,2)",
  "C3": "=ROUND(wards!B3*wards!D3/1000,1)",
  "D3": "=ROUND(wards!C3/(wards!B3*wards!D3/1000),2)",
  "E3": "=ROUND(MAX(0,wards!C3-wards!B3*wards!D3/1000),1)",
  "F3": "=IF(C3<3,\"Too few cases\",IF(D3>1.25,\"Investigate\",IF(D3<0.75,\"Learn from this ward\",\"As expected\")))",
  "A4": "=wards!A4",
  "B4": "=ROUND(wards!C4/wards!B4*1000,2)",
  "C4": "=ROUND(wards!B4*wards!D4/1000,1)",
  "D4": "=ROUND(wards!C4/(wards!B4*wards!D4/1000),2)",
  "E4": "=ROUND(MAX(0,wards!C4-wards!B4*wards!D4/1000),1)",
  "F4": "=IF(C4<3,\"Too few cases\",IF(D4>1.25,\"Investigate\",IF(D4<0.75,\"Learn from this ward\",\"As expected\")))",
  "A5": "=wards!A5",
  "B5": "=ROUND(wards!C5/wards!B5*1000,2)",
  "C5": "=ROUND(wards!B5*wards!D5/1000,1)",
  "D5": "=ROUND(wards!C5/(wards!B5*wards!D5/1000),2)",
  "E5": "=ROUND(MAX(0,wards!C5-wards!B5*wards!D5/1000),1)",
  "F5": "=IF(C5<3,\"Too few cases\",IF(D5>1.25,\"Investigate\",IF(D5<0.75,\"Learn from this ward\",\"As expected\")))",
  "A6": "=wards!A6",
  "B6": "=ROUND(wards!C6/wards!B6*1000,2)",
  "C6": "=ROUND(wards!B6*wards!D6/1000,1)",
  "D6": "=ROUND(wards!C6/(wards!B6*wards!D6/1000),2)",
  "E6": "=ROUND(MAX(0,wards!C6-wards!B6*wards!D6/1000),1)",
  "F6": "=IF(C6<3,\"Too few cases\",IF(D6>1.25,\"Investigate\",IF(D6<0.75,\"Learn from this ward\",\"As expected\")))",
  "A7": "=wards!A7",
  "B7": "=ROUND(wards!C7/wards!B7*1000,2)",
  "C7": "=ROUND(wards!B7*wards!D7/1000,1)",
  "D7": "=ROUND(wards!C7/(wards!B7*wards!D7/1000),2)",
  "E7": "=ROUND(MAX(0,wards!C7-wards!B7*wards!D7/1000),1)",
  "F7": "=IF(C7<3,\"Too few cases\",IF(D7>1.25,\"Investigate\",IF(D7<0.75,\"Learn from this ward\",\"As expected\")))"
}
```

## Common mistakes

- Calculates a rate per 100 days
- Shows negative avoidable infections for good wards
- Judges wards with one expected case: chance decides

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
