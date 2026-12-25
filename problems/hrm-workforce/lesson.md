# Headcount and turnover

"How many people work here?" HR says 512, Finance says 478, and the IT list shows 530. All three are right: HR counts contracts, Finance counts working time and IT counts accounts.

Before analysing anything about people, a company has to agree on what an employee is. This lesson helps you count employees on any given day, choose the right way of counting for each purpose, calculate turnover, and find out why people leave.

## Count employees on a given day

**Headcount** always belongs to a specific date, just like the balance of a bank account. A person counts if they joined on or before that day and have not left yet.

![Headcount on a given date](/lessons/hrm-workforce/snapshot.svg)

```sql
SELECT department, COUNT(*) AS headcount
FROM employees
WHERE hire_date <= DATE '2026-03-31'
  AND (leave_date IS NULL OR leave_date > DATE '2026-03-31')
GROUP BY department;
```

For example, when you count on 31 March:

| Employee | Joined | Left | Counted? |
|---|---|---|---|
| Hoa | 2024-05-02 | | Yes |
| Khoa | 2025-01-10 | 2026-03-31 | No, 31 March is the first day without them |
| Lam | 2026-04-01 | | No, not here yet |

Khoa is the tricky case. In this course, `leave_date` is the first day the employee no longer works. In your company the column may hold the last working day, and the comparison then becomes `>=`. Ask HR once and write the answer in your documentation.

Another very common mistake is using `WHERE leave_date IS NULL` in every report. That condition returns today's employees. If you use it for last year, everyone who has left since then disappears and the company looks smaller than it was.

## When do you use FTE?

**FTE** (full-time equivalent) counts working time. One full-time employee, one at 50% and one at 60% are three people but only 2.1 FTE.

Use headcount when you need to count people, for instance for seating or turnover. For productivity and cost, such as revenue per employee, FTE is fairer.

## Turnover

```formula
Turnover = employees who left in the period ÷ average headcount of the period
```

Orion Tech has 480 employees on 1 January. During the year 60 join and 40 leave, so on 31 December there are 500. Average headcount is 490, and **turnover** is 40 / 490 = 8.2%.

When the period is short, convert it to a full year so it can be compared. For example, 12 leavers in a quarter out of 490 is 2.4%, or about 9.8% a year. State clearly whether you are showing the quarterly or the yearly figure.

In a small team, a single departure makes the rate jump, so show the number of people next to it. And if staffing changes a lot with the season, use the average of all months instead of only the two ends of the period.

## Who leaves, and when?

| Type | Example | What it tells you |
|---|---|---|
| Voluntary | Resignation | Pay, manager, career |
| Involuntary | Dismissal, end of contract | Company decision |
| Regretted | A strong employee resigns | The number to watch |

Besides the reason, look at how long the person had been there. Imagine two teams that both lost 10 of 50 people, or 20%. In team X, 8 of the 10 left within four months, probably because the job was not what they had been promised in the interview. In team Y, 7 of the 10 had stayed for more than three years and moved to a competitor. Team X has to review recruiting and onboarding, team Y pay and career paths.

> [!TRY]
>
> Sales has 100 people in January and 100 in December, and 22 left during the year. Tech has 200 in January and 260 in December, and 23 left. A colleague says Tech has the higher turnover because 23 people left. What do you think?

> [!ANSWER]
>
> Turnover in Sales is 22 / 100 = 22%. Tech has 230 people on average, so its turnover is 23 / 230 = 10%. The colleague compared the number of leavers and forgot the size of the departments.
>
> The next step is to split the 22 leavers in Sales into voluntary and involuntary, and look at how long they had stayed.

## In short

Headcount always comes with a specific date. Use headcount for turnover and FTE for productivity. The turnover rate tells you whether there is a problem; the reasons and the length of service tell you what to do about it.
