# The Analysis Process

Good analysis is not "open the data and see what comes out". It follows a process that starts from a decision and ends with an action. This lesson uses a six-step version that the later courses build on, plus the four types of analytics.

## 1. Six steps from question to action

| Step | Goal | Key questions | Example: "Why did repeat purchases drop?" |
|---|---|---|---|
| **1. Ask** | Define the problem and the decision | Who will use the answer? What decision will it change? How will we measure success? | The CRM manager wants to decide whether to restart the loyalty voucher. Metric: 30-day repeat purchase rate. |
| **2. Prepare** | Find and collect the right data | Which tables? Which period? Is the data allowed to be used? | Orders, customers and voucher tables for the last 6 months. |
| **3. Process** | Clean and transform | Duplicates? Missing values? Test orders? Consistent definitions? | Remove test accounts and cancelled orders; one definition of "repeat". |
| **4. Analyze** | Find patterns and explain them | What changed, where, since when, why? | The drop started when the voucher ended and is strongest among new customers. |
| **5. Share** | Communicate the findings | What is the one main message? Which chart proves it? | One slide: repeat rate by cohort, before vs after the voucher ended. |
| **6. Act** | Turn findings into a decision and measure it | What do we do, who owns it, how will we know it worked? | Restart a smaller voucher for new customers only, A/B test it for 4 weeks. |

![The six-step analysis process](/lessons/fnd-analysis-process/six-steps.svg)

The process is a loop, not a straight line: in step 4 you often find a data problem and go back to step 3, or discover that the question in step 1 was wrong.

> Most failed analyses fail at step 1. If the question is vague ("Look at our sales data"), the answer will be vague too.

## 2. Four types of analytics

| Type | Question | Example | Typical methods |
|---|---|---|---|
| **Descriptive** | What happened? | Revenue last month was 3.1 billion VND, down 8% | Totals, averages, trends, dashboards |
| **Diagnostic** | Why did it happen? | The drop came from one region after a competitor opened | Breakdowns, drill-down, comparisons, root cause analysis |
| **Predictive** | What is likely to happen? | Next month's revenue will be about 2.9 billion VND | Forecasting, regression, machine learning |
| **Prescriptive** | What should we do? | Increase delivery coverage in that region; expected gain 200 million VND | Optimisation, simulation, experiments, recommendations |

![Four types of analytics](/lessons/fnd-analysis-process/analytics-types.svg)

Each type builds on the previous one: you cannot explain a drop you have not measured correctly. Most of a Data Analyst's work is descriptive and diagnostic, with a clear recommendation at the end.

## 3. Recognising the type from a question

- "How many users signed up last week?" → descriptive.
- "Why did sign-ups fall after the app update?" → diagnostic.
- "How many sign-ups do we expect during Tet?" → predictive.
- "Which channel should get next quarter's marketing budget?" → prescriptive.

## Key takeaways

- Ask → Prepare → Process → Analyze → Share → Act, and loop back when needed.
- Step 1 decides the quality of everything after it: define the decision and the metric first.
- Descriptive (what), diagnostic (why), predictive (what next), prescriptive (what to do).
