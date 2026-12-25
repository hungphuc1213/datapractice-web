# Deployment, governance & capstone

The report is finished on your computer. The next morning a colleague opens the file, clicks Refresh and gets an error, because the source path only exists on your machine. A report is only useful once others can work with it without you sitting next to them.

![Refresh fails because of a local path](/pbi/pq-error.webp)

This last lesson covers the time between a report leaving your computer and it supporting a decision. You learn to publish it, keep the data fresh, control who sees what, test it before delivery, and write a summary for management.

## From Desktop to Service

When you click *Publish*, both the semantic model and the report go to a workspace in the Power BI Service.

| Component | Role |
|---|---|
| Workspace | Where the team collaborates, with Admin, Member, Contributor and Viewer roles |
| App | The packaged version for end readers |
| Gateway | The bridge that lets the Service refresh data inside a private network |

Teams with strict processes usually separate Dev, Test and Prod environments, so that untested changes never reach the CEO. Some features depend on your organisation's licence.

## Keep refresh reliable

Most refresh errors come from paths. Say your file has seven queries, each containing `C:\Users\an\Desktop\orders.xlsx`. That folder does not exist on the server, so all seven fail. Create a **parameter** called `SourceFolder` and use it in all seven. When the source moves to SharePoint you change one value, and test and production can share the same file.

Also keep sources in a shared place instead of a personal computer, schedule the refresh before people read the report, and turn on failure notifications. As the fact table grows, incremental refresh loads only the new data. Show the time of the last update on the page, so readers know how fresh the numbers are.

## Who may see which data?

**Row-level security** (RLS) limits rows by role. A role for the South, for example, has the filter `dim_customer[region] = "South"`, and it spreads to the orders table through the relationship.

Keep two things in mind. RLS only applies to people with Viewer rights; anyone who can edit the workspace still sees every row. And hiding a visual or a page does not protect the data, because users may reach it in other ways.

It also helps to keep a metric dictionary with names, formulas, scope and owners, so that anyone can look things up later.

## Test before publishing

The four cards below look perfectly normal, but one of them is wrong.

![Average Order Value of 919,804 on a page about completed orders](/pbi/aov.webp)

The AOV card says 919,804, which is 1,527,793,850 divided by 1,661. The numerator is the revenue of completed orders, while the denominator counts every order. Divided by the 1,450 completed orders, the result is 1,053,651. Power BI shows no error here; only testing reveals it.

| Item | How to test |
|---|---|
| Reconciliation | Compare totals with the source system |
| Consistency | Numerator and denominator share one scope |
| Subtotals | Parts add up to the total |
| Filters | Try slicer combinations, including empty results |
| Permissions | Use *View as* for each role |

This testing does not take long. Take one number from the source system, such as 1,450 completed orders, and compare it with the card when no slicer is selected. Next, add up the bars of the city chart and see whether they also make 1,450. Then pick 2025 and one city, and compare with the same filter at the source. Finally choose a combination without data: the card should be blank or show 0, not an error. All of this takes about ten minutes.

## Capstone: Sales Overview 2025

The CEO needs a page to prepare the 2026 budget. You will build its calculations in the three exercises of this topic.

![The finished Sales Overview page](/pbi/dashboard.webp)

| Tier | Question | Exercise |
|---|---|---|
| KPI | How did 2025 go? | KPI set for the executive summary |
| Trend | Which months drove growth? | Revenue trend and YoY |
| Breakdown | Which markets contribute most? | Revenue contribution by city |

## Write the executive summary

![Monthly revenue and growth](/pbi/visual-130.webp)

Start the summary with the conclusion, continue with the evidence, and end with an action. For example:

> Revenue in 2025 grew by 9.0% to 1.53 billion VND, but the peak season slowed down. May (up 51.4%) and October (up 41.7%) drove the growth, while November fell by 4.8% and December by 8.7%. Ha Noi and Ho Chi Minh City contributed 54.4% of revenue. We recommend reviewing the Q4 promotion plan before raising the 2026 budget.

As you write, separate what the data shows from what you suspect. This data tells you that November fell, not why. The cause should be written as a hypothesis that still needs testing.

> [!TRY]
>
> Improve this summary: "In 2025 there were 1,661 orders. May was good. Some cities sold more. We should do more marketing."

> [!ANSWER]
>
> The text does not open with a conclusion, has no comparison, and its recommendation does not follow from the data. You could write instead:
>
> "Revenue in 2025 grew by 9.0%, but the peak season slowed down: November fell by 4.8% and December by 8.7%. Ha Noi and Ho Chi Minh City contributed 54.4% of revenue. We recommend reviewing the Q4 promotion plan in these two cities before approving the 2026 budget. The cause of the slowdown still needs to be verified."

## In short

Shared sources, parameters and a refresh schedule keep a report working after handover. Protect data with RLS rather than by hiding visuals. Spend ten minutes testing for consistency before you publish, and finish the report with a recommendation backed by evidence.
