# Types of Data

Before you analyse a column you need to know what kind of data it holds: it decides which calculations make sense and which chart fits. This lesson stays at the recognition level; the Statistics course goes deeper into each type.

## 1. By structure

| Type | What it looks like | Examples |
|---|---|---|
| **Structured** | Fixed rows and columns, every value has a known type | Orders table, bank transactions, an Excel sheet |
| **Semi-structured** | Has labels / keys but no fixed table shape | JSON from an app event, XML, email headers |
| **Unstructured** | No predefined structure | Customer reviews, call recordings, product photos, PDFs |

![Structured, semi-structured and unstructured data](/lessons/fnd-data-types/by-structure.svg)

Most analyst work starts with structured data. Semi-structured data (for example an app event stored as JSON) is usually flattened into columns first.

## 2. Qualitative vs quantitative

- **Qualitative (categorical)** data describes a quality or group: city, payment method, membership tier, "satisfied / not satisfied".
- **Quantitative (numerical)** data is a count or a measurement: number of orders, revenue, delivery time in minutes.

A trap: a value written with digits is not always quantitative. Phone numbers, postcodes and `customer_id = 10234` are **labels**. Adding or averaging them is meaningless.

## 3. The four levels of measurement

| Level | Group | What you can do | Examples |
|---|---|---|---|
| **Nominal** | Qualitative | Count, find the most common value | City, product category, payment method |
| **Ordinal** | Qualitative | Order / rank as well | Membership tier (Silver < Gold < Platinum), 1–5 star rating, education level |
| **Discrete** | Quantitative | Count whole units | Items in a basket, number of app logins, children in a household |
| **Continuous** | Quantitative | Measure any value in a range | Revenue, weight, delivery time, temperature |

![The four levels of measurement](/lessons/fnd-data-types/levels-of-measurement.svg)

Ordinal values have an order, but the gaps between them are not necessarily equal: the step from 1 to 2 stars is not guaranteed to mean the same as 4 to 5 stars.

## 4. By source: first, second and third-party data

| Type | Who collected it | Example for an e-commerce app |
|---|---|---|
| **First-party** | Your own company, from your own customers | Orders, app events, CRM records |
| **Second-party** | A partner's first-party data, shared with you directly | Sales data shared by a brand that sells on your platform |
| **Third-party** | An outside provider that aggregates data from many sources | Market research panels, purchased audience lists |

First-party data is usually the most reliable and the safest to use legally. Third-party data needs extra care about quality and about whether people agreed to it being shared.

## Key takeaways

- Structure: structured, semi-structured, unstructured.
- Qualitative describes groups; quantitative counts or measures. Digits do not make a column numeric.
- Four levels: nominal, ordinal (qualitative); discrete, continuous (quantitative).
- First-party data is your own; second-party comes from a partner; third-party is bought or aggregated.
