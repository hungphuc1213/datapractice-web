## Approach

1. `TEXTAFTER(leads!J2,"source=")` starts right after the key, wherever it is.
2. The value ends at the next "|". Appending "|" guarantees there is one: `TEXTAFTER(…)&"|"`.
3. `=TEXTBEFORE(TEXTAFTER(leads!J2,"source=")&"|","|")`; same for campaign; fill down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=leads!A2",
  "B2": "=TEXTBEFORE(TEXTAFTER(leads!J2,\"source=\")&\"|\",\"|\")",
  "C2": "=TEXTBEFORE(TEXTAFTER(leads!J2,\"campaign=\")&\"|\",\"|\")",
  "A3": "=leads!A3",
  "B3": "=TEXTBEFORE(TEXTAFTER(leads!J3,\"source=\")&\"|\",\"|\")",
  "C3": "=TEXTBEFORE(TEXTAFTER(leads!J3,\"campaign=\")&\"|\",\"|\")",
  "A4": "=leads!A4",
  "B4": "=TEXTBEFORE(TEXTAFTER(leads!J4,\"source=\")&\"|\",\"|\")",
  "C4": "=TEXTBEFORE(TEXTAFTER(leads!J4,\"campaign=\")&\"|\",\"|\")",
  "A5": "=leads!A5",
  "B5": "=TEXTBEFORE(TEXTAFTER(leads!J5,\"source=\")&\"|\",\"|\")",
  "C5": "=TEXTBEFORE(TEXTAFTER(leads!J5,\"campaign=\")&\"|\",\"|\")",
  "A6": "=leads!A6",
  "B6": "=TEXTBEFORE(TEXTAFTER(leads!J6,\"source=\")&\"|\",\"|\")",
  "C6": "=TEXTBEFORE(TEXTAFTER(leads!J6,\"campaign=\")&\"|\",\"|\")",
  "A7": "=leads!A7",
  "B7": "=TEXTBEFORE(TEXTAFTER(leads!J7,\"source=\")&\"|\",\"|\")",
  "C7": "=TEXTBEFORE(TEXTAFTER(leads!J7,\"campaign=\")&\"|\",\"|\")",
  "A8": "=leads!A8",
  "B8": "=TEXTBEFORE(TEXTAFTER(leads!J8,\"source=\")&\"|\",\"|\")",
  "C8": "=TEXTBEFORE(TEXTAFTER(leads!J8,\"campaign=\")&\"|\",\"|\")",
  "A9": "=leads!A9",
  "B9": "=TEXTBEFORE(TEXTAFTER(leads!J9,\"source=\")&\"|\",\"|\")",
  "C9": "=TEXTBEFORE(TEXTAFTER(leads!J9,\"campaign=\")&\"|\",\"|\")",
  "A10": "=leads!A10",
  "B10": "=TEXTBEFORE(TEXTAFTER(leads!J10,\"source=\")&\"|\",\"|\")",
  "C10": "=TEXTBEFORE(TEXTAFTER(leads!J10,\"campaign=\")&\"|\",\"|\")",
  "A11": "=leads!A11",
  "B11": "=TEXTBEFORE(TEXTAFTER(leads!J11,\"source=\")&\"|\",\"|\")",
  "C11": "=TEXTBEFORE(TEXTAFTER(leads!J11,\"campaign=\")&\"|\",\"|\")",
  "A12": "=leads!A12",
  "B12": "=TEXTBEFORE(TEXTAFTER(leads!J12,\"source=\")&\"|\",\"|\")",
  "C12": "=TEXTBEFORE(TEXTAFTER(leads!J12,\"campaign=\")&\"|\",\"|\")",
  "A13": "=leads!A13",
  "B13": "=TEXTBEFORE(TEXTAFTER(leads!J13,\"source=\")&\"|\",\"|\")",
  "C13": "=TEXTBEFORE(TEXTAFTER(leads!J13,\"campaign=\")&\"|\",\"|\")",
  "A14": "=leads!A14",
  "B14": "=TEXTBEFORE(TEXTAFTER(leads!J14,\"source=\")&\"|\",\"|\")",
  "C14": "=TEXTBEFORE(TEXTAFTER(leads!J14,\"campaign=\")&\"|\",\"|\")",
  "A15": "=leads!A15",
  "B15": "=TEXTBEFORE(TEXTAFTER(leads!J15,\"source=\")&\"|\",\"|\")",
  "C15": "=TEXTBEFORE(TEXTAFTER(leads!J15,\"campaign=\")&\"|\",\"|\")",
  "A16": "=leads!A16",
  "B16": "=TEXTBEFORE(TEXTAFTER(leads!J16,\"source=\")&\"|\",\"|\")",
  "C16": "=TEXTBEFORE(TEXTAFTER(leads!J16,\"campaign=\")&\"|\",\"|\")"
}
```

## Common mistakes

- Takes the text after the first "=" -> keys come in any order, search for "source=" itself
- Does not add "|" before TEXTBEFORE -> when source is the last key there is no "|" after it and the result is #N/A
- Stops after TEXTAFTER for the campaign -> the following keys ("|medium=…") stay attached

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
