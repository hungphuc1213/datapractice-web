# Maintenance and production planning

Customers order 300 bicycles a day, and the factory has never made more than 245. The director plans to buy another paint booth for 2 billion VND. An analyst takes a stopwatch to the four stations and finds that the slowest one is assembly; painting is not the cause.

This lesson helps you judge how reliable machines are, find the station that limits the whole line, and check whether the production plan was really carried out.

## Does it fail often or take long to repair?

| Metric | Formula | Question |
|---|---|---|
| MTBF | run time / number of failures | How long does it run without a failure? |
| MTTR | repair time / number of repairs | How long does a repair take? |

```formula
Technical availability = MTBF ÷ (MTBF + MTTR)
```

Two machines can stand still for the same time and still need different treatment. In this example both run for 400 hours and stop for 20:

| | Failures | MTBF | MTTR | Availability |
|---|---|---|---|---|
| Press | 20 | 20 h | 1 h | 95.2% |
| Welder | 2 | 200 h | 10 h | 95.2% |

The press fails constantly but is repaired quickly, so it needs a search for the root cause and regular maintenance. The welder rarely fails but takes 10 hours to repair, so it needs spare parts in stock and trained staff.

When you count failures, only include unplanned stops. If you count routine oil changes too, a well-kept machine looks worse than a neglected one.

## Takt time and cycle time

```formula
Takt time = available working time ÷ customer demand
```

Suppose a day has 450 working minutes, or 27,000 seconds, and customers need 300 bicycles. **Takt time** is 27,000 / 300 = 90 seconds. To meet the orders, a finished bicycle has to leave the line every 90 seconds.

Takt time is set by customer demand. The time a station actually needs per unit is its **cycle time**. A station whose cycle time is longer than the takt time cannot keep up.

## Find the bottleneck

| Station | Cycle time | Against takt 90 s |
|---|---|---|
| Welding | 70 s | ok |
| Painting | 85 s | ok, little reserve |
| Assembly | 110 s | too slow |
| Inspection | 60 s | ok |

![Cycle times against the takt time](/lessons/mfg-maintenance-planning/bottleneck.svg)

The slowest station determines the output of the whole line and is called the **bottleneck**.

```formula
Capacity of the line = available time ÷ cycle time of the bottleneck
```

Assembly takes 110 seconds here, so capacity is 27,000 / 110 = 245 bicycles, exactly what the factory achieves today. With a paint booth for 2 billion, painting gets faster but the line still makes 245. Moving 20 seconds of work from assembly to inspection, on the other hand, brings assembly down to 90 seconds and inspection up to 80, and capacity rises to 300. The cost is one table and one day of training.

On the shop floor you can often see the bottleneck: unfinished goods pile up right in front of it, while the station behind it waits. Measure again after each improvement, because the bottleneck moves to another station.

## Was the plan carried out?

![Schedule attainment per product](/lessons/mfg-maintenance-planning/attainment.svg)

```formula
Schedule attainment = Σ min(actual, plan) ÷ Σ plan
```

**Schedule attainment** compares output with the plan for each product. Making too many of one model does not replace the missing units of another, so the surplus does not count.

| Model | Plan | Actual | Counts |
|---|---|---|---|
| City | 100 | 150 | 100 |
| Mountain | 100 | 50 | 50 |
| Total | 200 | 200 | 150 |

In total the factory made 200 of 200 bicycles. By model it only reached 150 / 200 = 75%. Customers are still waiting for 50 mountain bikes, while 50 city bikes that nobody ordered sit in the warehouse.

```sql
SELECT week,
       SUM(LEAST(actual_qty, plan_qty)) * 100.0 / NULLIF(SUM(plan_qty), 0) AS attainment_pct
FROM production_plan
GROUP BY week;
```

> [!TRY]
>
> A day has 400 working minutes and customers need 200 units. Station A takes 100 seconds, B 130 and C 90. Calculate the takt time and the capacity. Would making station A 20% faster be enough to meet the orders?

> [!ANSWER]
>
> Takt time = 24,000 / 200 = 120 seconds. Station B needs 130 seconds, so capacity = 24,000 / 130 = 184 units, 16 short.
>
> Making A faster does not help, because B is still the bottleneck. If you move 15 seconds of work from B to C, B takes 115 seconds and C 105. Capacity rises to 208 units and the orders are met.

## In short

MTBF tells you how often a machine fails and MTTR how long a repair takes, and each calls for its own remedy. The slowest station determines the output of the line, so invest there first. When you evaluate a plan, calculate it per product instead of only looking at the total.
