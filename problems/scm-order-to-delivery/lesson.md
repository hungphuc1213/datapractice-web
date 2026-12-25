# From order to delivery

"Our average delivery time is 2.9 days." That is no comfort to a customer who has waited eight. In logistics, averages go into reports for management, while the slowest orders are the ones customers call about.

This lesson helps you measure how often orders arrive on time and complete, find the stage that slows everything down, and describe the service with numbers closer to what customers experience than an average.

## On time and in full

The most common metric is **OTIF** (on time, in full). An order only passes when it is both on time and complete.

| Order | On time | In full | OTIF |
|---|---|---|---|
| 101 | yes | yes | yes |
| 102 | yes | 9 of 10 units | no |
| 103 | one day late | yes | no |

OTIF is measured on the whole order. Four complete items and one missing item still count as a failure, because the customer did not get what they ordered.

You cannot derive OTIF from the two separate rates. Suppose 184 of 200 orders are on time (92%) and 190 are complete (95%). Multiplying gives 87.4%, but counting order by order shows 178 that pass both, or 89%. To get it right, check both conditions on each row and then count.

The reference is the first date promised to the customer. If postponed dates were accepted, every team would easily reach 100%. And an order that is past its date and not yet delivered fails right away; do not wait for a delivery date.

## Where does the time go?

The total delivery time, usually called **lead time**, consists of several stages in a row: waiting in the warehouse, long-distance transport, and delivery to the door.

![Legs of the lead time](/lessons/scm-order-to-delivery/lead-legs.svg)

Before looking for a solution, find out where the days are. A faster truck does not help if the parcel has already waited a day in the warehouse.

```formula
Warehouse share = total warehouse days / total lead time days
```

Note that the formula divides a total by a total. Try it with these two orders:

| Order | Warehouse | Total | Ratio |
|---|---|---|---|
| A | 1 day | 1 day | 100% |
| B | 1 day | 10 days | 10% |

Averaging the two shares gives 55%, and you would think the warehouse is the problem. Total over total shows that the warehouse takes only 2 / 11 = 18%; most of the time is really spent on the road.

## Use percentiles instead of the average

A few very slow orders easily distort an average. Logistics therefore often uses percentiles: **P50** is the time of a typical order, and **P90** is the time within which nine out of ten orders arrive.

Take ten deliveries that took 1, 2, 2, 2, 2, 3, 3, 3, 4 and 12 days. The average is 3.4 days, but only two orders were slower than that. A typical order takes 2.5 days, and nine out of ten arrive within 4 days. If you promise customers 4 days, nine will be satisfied and you only have to call one.

The distance between P50 and P90 shows how stable the service is. A region with a P50 of 2 and a P90 of 8 serves customers worse than one with 3 and 4, even though its typical order arrives a day sooner.

```python
shipments.groupby("region")["lead_days"].quantile(0.9)
```

## A few things to check in the data

- Undelivered orders have no lead time yet. Leave them out of the percentiles, but state how many there are.
- Agree on calendar days or working days, and write it in the report.
- A parcel may be scanned several times; keep the first scan of each status.
- A delivery date before the order date usually comes from a time zone error or a typing mistake.

> [!TRY]
>
> An order was promised for 5 June. On 4 June the team moved the date to 8 June. Everything arrived on 7 June. Does it pass OTIF? And how do you count another order promised for 5 June that is still undelivered on 10 June?

> [!ANSWER]
>
> The first order fails, because it arrived two days after the original promise of 5 June.
>
> The second also fails, and it has to be counted now. If you wait for a delivery date, today's report looks better than reality.

## In short

OTIF requires both conditions on the whole order, compared with the first promise. Find the stage that takes the most time before you suggest a solution. When you report delivery times, give both P50 and P90, so readers see the experience of most customers and of those who wait the longest.
