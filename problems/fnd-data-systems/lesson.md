# Data Systems

Before data reaches your SQL query or dashboard, it passes through several systems. You do not need to build them as an analyst, but you need to know where your numbers come from and why they are sometimes late or different.

## 1. Where data is stored

| System | Built for | Data shape | Example |
|---|---|---|---|
| **Database (operational)** | Running the app: saving each order, payment, login as it happens | Structured, current state | The app's PostgreSQL or MySQL database |
| **Data warehouse** | Analysis and reporting across the whole company | Structured, cleaned, with history | BigQuery, Snowflake, Redshift, a reporting PostgreSQL |
| **Data lake** | Storing large volumes of raw data cheaply, in any format | Structured, semi-structured and unstructured files | Files on cloud storage (S3, GCS) |

Many companies now combine the last two ("lakehouse"), but the idea stays the same: raw data is kept cheaply, and a cleaned, modelled layer is used for analysis.

## 2. OLTP vs OLAP

| | **OLTP** (Online Transaction Processing) | **OLAP** (Online Analytical Processing) |
|---|---|---|
| Purpose | Record transactions | Analyse many transactions |
| Typical query | "Insert this order", "update this balance" | "Revenue by month and region for 3 years" |
| Rows per query | A few | Millions |
| Lives in | Operational database | Data warehouse |
| Main user | The application | Analysts, BI tools |

![OLTP vs OLAP](/lessons/fnd-data-systems/oltp-vs-olap.svg)

Running heavy analytical queries directly on the OLTP database can slow the app for real customers. That is one reason a separate warehouse exists.

## 3. ETL vs ELT and pipelines

A **pipeline** moves data from sources (app database, payment gateway, marketing tools, spreadsheets) into the warehouse on a schedule.

- **ETL** (Extract → Transform → Load): data is cleaned and reshaped *before* it is loaded into the warehouse. Common when storage and compute were expensive.
- **ELT** (Extract → Load → Transform): raw data is loaded first, then transformed *inside* the warehouse with SQL. Common with modern cloud warehouses; tools like dbt work this way.

Pipelines usually run hourly or daily. That explains common questions:

- "Why doesn't the dashboard show today's orders yet?" The daily job has not run.
- "Why does finance's number differ from mine?" Different source, different refresh time, or a different transformation rule.

## 4. BI tools

A **BI (Business Intelligence) tool** connects to the warehouse and turns tables into charts and dashboards that business users can filter themselves. Common choices: **Looker Studio** (free, Google ecosystem), **Power BI** (Microsoft ecosystem) and **Tableau**.

## 5. The full picture

![From source systems to decisions](/lessons/fnd-data-systems/data-stack.svg)

```
App database ─┐
Payment API  ─┼─► Pipeline (ETL / ELT) ─► Data warehouse ─► SQL / Python ─► BI dashboard
Marketing    ─┘        (scheduled)          (+ data lake)      (analyst)       (business users)
```

## Key takeaways

- Operational database runs the app; warehouse serves analysis; lake keeps raw data cheaply.
- OLTP = many small writes; OLAP = big read-heavy analytical queries.
- ETL transforms before loading; ELT loads first, transforms in the warehouse.
- Pipelines run on schedules, which explains delays and mismatched numbers.
