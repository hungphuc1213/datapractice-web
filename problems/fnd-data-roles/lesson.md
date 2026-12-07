# The Data Jobs

"Working in data" covers several different jobs. Job titles also vary between companies, so judge a role by its daily work, not by its name. This lesson compares the five roles you will meet most often.

## 1. The five roles at a glance

| Role | Main question | Typical output | Core tools |
|---|---|---|---|
| **Data Analyst (DA)** | What happened, why, and what should we do? | Analyses, reports, dashboards, recommendations | SQL, Excel / Google Sheets, a BI tool, Python |
| **Business Analyst (BA)** | What does the business need, and how should the process or product work? | Requirements, process maps, user stories, specs | Documents, diagrams, Excel, some SQL |
| **BI Developer** | How do we give everyone reliable, self-service numbers? | Data models, semantic layers, production dashboards | SQL, Power BI / Looker Studio / Tableau, DAX |
| **Data Engineer (DE)** | How does data get from the source systems to the warehouse, on time and correct? | Pipelines, warehouse tables, data quality checks | SQL, Python, Airflow, Spark, cloud services |
| **Data Scientist (DS)** | What will happen, and can we automate the decision? | Predictive models, experiments, recommendation systems | Python, statistics, machine learning libraries |

![The five data roles](/lessons/fnd-data-roles/five-roles.svg)

## 2. A day in each role

The same problem ("Card payment success rate dropped last week") lands on several desks:

- **Data Engineer** checks whether the payment logs arrived complete. A broken pipeline can look exactly like a real drop.
- **Data Analyst** splits the success rate by bank, device and app version, finds the drop is concentrated on one bank after an app update, and recommends a fix with the expected impact.
- **BI Developer** adds a "success rate by bank" view and an alert to the payments dashboard so the next drop is caught on day one.
- **Business Analyst** writes the requirement for the product team: retry logic, error messages, acceptance criteria.
- **Data Scientist** builds a model that predicts which transactions are likely to fail so they can be routed to another gateway.

## 3. Skills that matter

Across all roles, three groups of skills come up:

1. **Technical**: SQL (almost every role), spreadsheets, a BI tool, Python for analysts and above.
2. **Analytical thinking**: breaking a vague question into measurable parts, checking numbers, knowing basic statistics.
3. **Business & communication**: understanding how the company makes money, writing clearly, presenting a recommendation.

For a Data Analyst, the order of learning that works for most people is: data foundations → SQL → spreadsheets → BI / visualisation → Python → statistics and business cases.

## 4. Career paths

There is no single ladder, but common moves are:

- **Junior DA → DA → Senior DA → Analytics Lead / Manager** (more scope, mentoring, owning a business area).
- **DA → BI Developer or Analytics Engineer** (more modelling and engineering).
- **DA → Data Scientist** (more statistics and machine learning).
- **DA → Product / Business roles** (using analysis to own decisions directly).

## Key takeaways

- Judge a role by its question and output, not its title.
- DA explains and recommends; BA specifies requirements; BI builds reliable self-service reporting; DE moves and prepares data; DS predicts and automates.
- SQL plus analytical thinking plus business sense is the shared base of almost every data job.
