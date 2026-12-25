# Engagement and attrition

The yearly survey says that 82% of employees are satisfied. The same month, the four best engineers hand in their notice. The survey was not wrong; these four simply had not answered.

In this lesson you learn to measure engagement, read absence figures fairly, look for signs of attrition without tracking individuals, and publish survey results while keeping the promise of anonymity.

## Measure engagement with eNPS

**eNPS** is based on a single question: from 0 to 10, how likely are you to recommend this company as a place to work?

![Promoters, passives and detractors](/lessons/hrm-engagement-attrition/enps.svg)

| Answer | Group |
|---|---|
| 9 or 10 | Promoters |
| 7 or 8 | Passives |
| 0 to 6 | Detractors |

```formula
eNPS = % promoters − % detractors
```

The result lies between −100 and +100. Suppose 100 answers contain 45 promoters, 35 passives and 20 detractors. eNPS is 45 − 20 = +25. If 10 passives become detractors, eNPS drops to +15, while the average score only moves from about 7.6 to 7.4. The metric is more sensitive than the average, so be careful with small teams: in a team of eight, one person changing their mind shifts it by 12 points or more.

Look at the response rate before you read the score. If only 40 of 100 people answer, you know nothing about the other 60. And if 85% answered last year but only 40% this year, that alone is a worrying finding.

## Reading absence figures

```formula
Absence rate = days absent ÷ days that should have been worked
```

The denominator only contains scheduled working days. Planned holidays do not count as absence.

Two teams can have the same rate and completely different stories. Say each has 20 people, 440 working days in the month and 22 days of absence, or 5%. In team P one person has a long illness and misses all 22 days. That is a private matter, and what the team needs is extra support. In team Q, 15 people each miss a day or two, mostly on Mondays, so the manager should review workload and schedules. That is why you show the number of people and the number of absences next to the rate.

## Looking for signs of attrition

The right approach is to compare groups, not to examine individuals.

| Factor | Left within 12 months |
|---|---|
| Compa-ratio below 0.85 | 24% |
| Compa-ratio 0.85 or more | 9% |
| No promotion for 3 years | 19% |
| Manager changed twice in a year | 21% |

Employees paid well below the market leave 2.7 times as often as the rest. Suppose this group has 40 people and adjusting their pay costs 1.2 billion a year. If their attrition falls from 24% to 9%, the company avoids 6 departures. Replacing one person costs about 250 million, so it saves 1.5 billion, enough to cover the cost.

This calculation only holds if pay is really the cause. A higher rate shows that two things are related, so suggest trying it in one department first.

> [!WARNING] Do not make a list of people about to leave
>
> A list saying "these five are about to quit" may be wrong, and it changes how managers treat them. Only use data that employees know is being used. Reading messages or tracking keyboards destroys trust across the whole company.

## Keep the promise of anonymity

Hiding the results of small groups is a good idea, but not enough.

![Finding a hidden value by subtraction](/lessons/hrm-engagement-attrition/subtraction.svg)

For example, a department has 20 answers with an average of 7.0. Team A within it has 17 answers with an average of 7.4. The remaining three people are hidden to protect them. But anyone can work backwards: (20 × 7.0 − 17 × 7.4) / 3 = 4.7. Now everybody knows that these three are unhappy.

When you hide a small group, hide a second one as well or merge them, so that nothing can be subtracted. In the query, set a minimum number of answers from the start:

```sql
SELECT team,
       COUNT(*) AS answers,
       CASE WHEN COUNT(*) >= 5
            THEN ROUND(100.0 * (COUNT(*) FILTER (WHERE score >= 9)
                              - COUNT(*) FILTER (WHERE score <= 6)) / COUNT(*), 1)
       END AS enps
FROM survey_answers
GROUP BY team;
```

> [!TRY]
>
> Team North has 30 people and 27 answers, with 12 promoters and 6 detractors. Team South has 30 people and 10 answers, with 6 promoters and 1 detractor. Which team is happier?

> [!ANSWER]
>
> Team North has an eNPS of (12 − 6) / 27 = +22 with a response rate of 90%. Team South has (6 − 1) / 10 = +50, but only 33% answered.
>
> South scores higher, but 20 people stayed silent, so the teams cannot be compared yet. In the report, write: "South reaches +50, based on 10 of 30 people." Then find out why so many did not answer.

## In short

eNPS always needs the response rate beside it. The same absence rate can come from one long illness or many short absences. When you look for causes of attrition, compare groups and test your idea before concluding. Before publishing, try to calculate backwards and see whether any small group is exposed.
