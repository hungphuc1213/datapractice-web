# Recruitment analytics

A job advert brings in 600 applications, and the team celebrates a record. Three months later, three of the six people hired from it have already left. Meanwhile, employee referrals produced only a few dozen applications and five hires, and all five are still there.

Many applications do not guarantee good hiring. In this lesson you learn to read a recruitment funnel, measure hiring time from two angles, and compare sources by both cost and quality.

## The recruitment funnel

| Step | People | Passed on |
|---|---|---|
| Applied | 400 | |
| Screened | 120 | 30% |
| Interviewed | 40 | 33% |
| Offer | 10 | 25% |
| Hired | 8 | 80% |

![Hiring funnel](/lessons/hrm-recruitment/funnel.svg)

The company decides the first four steps, but the last one belongs to the candidate. The share of candidates who say yes is the **offer acceptance rate**.

Suppose it falls from 80% to 50%, so only five of ten offers are accepted. The usual reaction is to look for more candidates. Yet the earlier steps are fine; candidates only decline at the last minute, perhaps because the salary is low or because they waited three weeks for an answer. Fixing the offer will help much more.

When you build the funnel, follow the same group of people. Take everyone who applied in March and track them through every step, even if they accept in May. If you divide the hires in May by the applications in May, you compare two different groups.

## How long does hiring take?

| Metric | From | To | Shows |
|---|---|---|---|
| Time to fill | Position opened | Offer accepted | How long the team works with an empty chair |
| Time to hire | Candidate applied | Offer accepted | How fast you treat a candidate |

![Time to fill and time to hire](/lessons/hrm-recruitment/clocks.svg)

For example, a position opens on 1 March. The person who is hired applies on 20 March and accepts on 10 April. **Time to fill** is 40 days and **time to hire** 21 days. The process is quite fast, but it took 19 days for the right person to apply. So improve the job advert first; the interviews can stay as they are.

Report the median. A single specialist position that stays open for 200 days is enough to distort the company average.

Remember too that time to fill only exists for positions that have been filled. The hardest ones are still open and do not show up in the figure. So add a line such as "7 positions still open, the longest for 160 days".

## Which source works best?

```formula
Cost per hire = (advertising + agency fees + working time of the team) ÷ hires
```

| Source | Applicants | Hires | Cost | Cost per hire | Still here after 6 months |
|---|---|---|---|---|---|
| Job site | 300 | 5 | 50 m | 10 m | 3 of 5 |
| Referral | 30 | 4 | 16 m | 4 m | 4 of 4 |
| Agency | 20 | 2 | 80 m | 40 m | 2 of 2 |

The job board brings the most candidates, but after six months only three of its five hires remain. Per person who stays, the job board costs 16.7 million, referrals 4 million and headhunting 40 million. Referrals clearly deserve more investment.

Still, four people is a very small sample. Collect a full year of data before you decide to drop a source.

## Measuring the quality of hiring

No single metric captures the quality of hiring, so people usually combine a few simple ones: the share still employed after 6 or 12 months, the evaluation after probation, and the time until someone works independently.

Only include people who have been there long enough. For someone who joined three weeks ago, you cannot say yet whether they will stay for six months.

```python
report = pd.Timestamp("2026-06-30")
mature = hires[hires["start_date"] <= report - pd.DateOffset(months=6)]
stayed = mature["leave_date"].isna() | (mature["leave_date"] >= mature["start_date"] + pd.DateOffset(months=6))
stayed.groupby(mature["source"]).mean()
```

> [!TRY]
>
> A report says: "Time to fill fell from 45 to 28 days, so we are hiring faster." In the same quarter, the 5 hardest positions stayed open while 9 easy ones were filled. What do you answer?

> [!ANSWER]
>
> The figure fell because the kind of positions changed. The previous quarter included hard positions, while this quarter only easy ones were filled and counted. The five open positions do not appear at all.
>
> For a proper comparison, look at the same type of position in both quarters, and add how many positions are still open and for how long.

## In short

Follow one group of candidates through the whole funnel to see where they drop out. Time to fill tells you how long the company waits, time to hire how fast the process is. When you choose between sources, look at the people who stay, and do not forget the positions that are still open.
