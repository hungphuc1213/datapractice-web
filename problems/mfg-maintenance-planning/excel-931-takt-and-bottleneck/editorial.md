## Approach

1. `MAX` over the whole column finds the bottleneck.
2. The line is only as fast as its slowest station.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=stations!A2",
  "B2": "=ROUND((stations!B2/stations!C2),1)",
  "C2": "=INT(ROUND(settings!$A$2*60/(stations!B2/stations!C2),6))",
  "D2": "=ROUND((stations!B2/stations!C2)/(settings!$A$2*60/settings!$B$2),3)",
  "E2": "=IF(B2=MAX($B$2:$B$7),\"Bottleneck\",IF(D2>1,\"Too slow\",\"OK\"))",
  "A3": "=stations!A3",
  "B3": "=ROUND((stations!B3/stations!C3),1)",
  "C3": "=INT(ROUND(settings!$A$2*60/(stations!B3/stations!C3),6))",
  "D3": "=ROUND((stations!B3/stations!C3)/(settings!$A$2*60/settings!$B$2),3)",
  "E3": "=IF(B3=MAX($B$2:$B$7),\"Bottleneck\",IF(D3>1,\"Too slow\",\"OK\"))",
  "A4": "=stations!A4",
  "B4": "=ROUND((stations!B4/stations!C4),1)",
  "C4": "=INT(ROUND(settings!$A$2*60/(stations!B4/stations!C4),6))",
  "D4": "=ROUND((stations!B4/stations!C4)/(settings!$A$2*60/settings!$B$2),3)",
  "E4": "=IF(B4=MAX($B$2:$B$7),\"Bottleneck\",IF(D4>1,\"Too slow\",\"OK\"))",
  "A5": "=stations!A5",
  "B5": "=ROUND((stations!B5/stations!C5),1)",
  "C5": "=INT(ROUND(settings!$A$2*60/(stations!B5/stations!C5),6))",
  "D5": "=ROUND((stations!B5/stations!C5)/(settings!$A$2*60/settings!$B$2),3)",
  "E5": "=IF(B5=MAX($B$2:$B$7),\"Bottleneck\",IF(D5>1,\"Too slow\",\"OK\"))",
  "A6": "=stations!A6",
  "B6": "=ROUND((stations!B6/stations!C6),1)",
  "C6": "=INT(ROUND(settings!$A$2*60/(stations!B6/stations!C6),6))",
  "D6": "=ROUND((stations!B6/stations!C6)/(settings!$A$2*60/settings!$B$2),3)",
  "E6": "=IF(B6=MAX($B$2:$B$7),\"Bottleneck\",IF(D6>1,\"Too slow\",\"OK\"))",
  "A7": "=stations!A7",
  "B7": "=ROUND((stations!B7/stations!C7),1)",
  "C7": "=INT(ROUND(settings!$A$2*60/(stations!B7/stations!C7),6))",
  "D7": "=ROUND((stations!B7/stations!C7)/(settings!$A$2*60/settings!$B$2),3)",
  "E7": "=IF(B7=MAX($B$2:$B$7),\"Bottleneck\",IF(D7>1,\"Too slow\",\"OK\"))"
}
```

## Common mistakes

- Forgets the parallel workplaces -> the wrong station becomes the bottleneck
- Mixes minutes and seconds -> the capacity is 60 times too small
- Divides takt by cycle -> overloaded stations look relaxed

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
