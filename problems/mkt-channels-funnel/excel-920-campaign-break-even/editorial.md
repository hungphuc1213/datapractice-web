## Approach

1. Protect the division with `IF`.
2. The break-even ROAS is 1 ÷ margin.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=campaigns!A2",
  "B2": "=IF(campaigns!C2=0,\"no orders\",ROUND(campaigns!B2/campaigns!C2,1))",
  "C2": "=ROUND(campaigns!D2/campaigns!B2,2)",
  "D2": "=ROUND(campaigns!D2*campaigns!E2-campaigns!B2,0)",
  "E2": "=IF(D2>0,\"Scale\",\"Fix or stop\")",
  "A3": "=campaigns!A3",
  "B3": "=IF(campaigns!C3=0,\"no orders\",ROUND(campaigns!B3/campaigns!C3,1))",
  "C3": "=ROUND(campaigns!D3/campaigns!B3,2)",
  "D3": "=ROUND(campaigns!D3*campaigns!E3-campaigns!B3,0)",
  "E3": "=IF(D3>0,\"Scale\",\"Fix or stop\")",
  "A4": "=campaigns!A4",
  "B4": "=IF(campaigns!C4=0,\"no orders\",ROUND(campaigns!B4/campaigns!C4,1))",
  "C4": "=ROUND(campaigns!D4/campaigns!B4,2)",
  "D4": "=ROUND(campaigns!D4*campaigns!E4-campaigns!B4,0)",
  "E4": "=IF(D4>0,\"Scale\",\"Fix or stop\")",
  "A5": "=campaigns!A5",
  "B5": "=IF(campaigns!C5=0,\"no orders\",ROUND(campaigns!B5/campaigns!C5,1))",
  "C5": "=ROUND(campaigns!D5/campaigns!B5,2)",
  "D5": "=ROUND(campaigns!D5*campaigns!E5-campaigns!B5,0)",
  "E5": "=IF(D5>0,\"Scale\",\"Fix or stop\")",
  "A6": "=campaigns!A6",
  "B6": "=IF(campaigns!C6=0,\"no orders\",ROUND(campaigns!B6/campaigns!C6,1))",
  "C6": "=ROUND(campaigns!D6/campaigns!B6,2)",
  "D6": "=ROUND(campaigns!D6*campaigns!E6-campaigns!B6,0)",
  "E6": "=IF(D6>0,\"Scale\",\"Fix or stop\")",
  "A7": "=campaigns!A7",
  "B7": "=IF(campaigns!C7=0,\"no orders\",ROUND(campaigns!B7/campaigns!C7,1))",
  "C7": "=ROUND(campaigns!D7/campaigns!B7,2)",
  "D7": "=ROUND(campaigns!D7*campaigns!E7-campaigns!B7,0)",
  "E7": "=IF(D7>0,\"Scale\",\"Fix or stop\")"
}
```

## Common mistakes

- Shows 0 when there are no orders -> the worst campaign looks like the cheapest
- Revenue minus spend -> the cost of the products is missing
- Uses ROAS ≥ 3 for everybody -> wrong for products with a small or a large margin

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
