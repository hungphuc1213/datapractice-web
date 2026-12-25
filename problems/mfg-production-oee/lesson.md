# Production and OEE

Line 3 at Kova Works runs all day. The lights are green, the workers are busy, and 342 good bicycle frames come off the line. The supervisor is happy until someone asks how many it should have been. The answer is 450.

The missing 108 frames were lost somewhere during the shift. This lesson introduces OEE, the metric that helps you find where, and shows how to calculate it for one shift and for a whole week.

## What is OEE made of?

**OEE** (overall equipment effectiveness) compares the good units a machine makes with the maximum it could make in the planned time. It has three components:

![OEE losses in units](/lessons/mfg-production-oee/losses.svg)

| Factor | Question | Formula |
|---|---|---|
| Availability | Was the machine running? | run time / planned time |
| Performance | Was it running at full speed? | ideal cycle time × total units / run time |
| Quality | Were the parts good the first time? | good units / total units |

```formula
OEE = availability × performance × quality
```

Calculate it for line 3. The shift is 480 minutes with a planned break of 30, so planned time is 450 minutes. A breakdown takes 45 minutes, leaving 405 minutes of run time. One frame ideally takes 1 minute. At the end there are 360 frames, 342 of them good.

Availability is 405 / 450 = 90.0%. Performance is 1 × 360 / 405 = 88.9%. Quality is 342 / 360 = 95.0%. Multiplied, OEE is 0.900 × 0.889 × 0.950 = 76.0%.

You can check this with a shorter calculation: good units times ideal time, divided by planned time, or 342 × 1 / 450 = 76.0%. If the two results differ, one kind of time is not defined consistently.

## Where is the time lost?

| Loss | Factor | Typical examples |
|---|---|---|
| Breakdowns | Availability | Broken tool, missing material |
| Changeovers | Availability | Switching from size M to size L |
| Short stops | Performance | Sensor blocked for 40 seconds |
| Slow running | Performance | Worn tool, cautious setting |
| Defects | Quality | Bad weld, scratches |
| Start-up scrap | Quality | First pieces after a changeover |

Frames are easier to picture than percentages. Of the 450 possible frames, line 3 lost 45 to the breakdown, 45 to slow running and 18 to defects. On the shop floor everybody talks about the 18 defects, because they are lying in the scrap bin. Nobody sees the 45 frames lost to slow running, although they cost as much as the breakdown.

## What counts as planned time?

Lunch breaks and shifts without orders are not part of planned time. Changeovers are, and they lower availability. If you leave them out, OEE looks better, but you also hide one of the biggest opportunities to improve.

When performance is above 100%, check the data. Usually the ideal time in the system is wrong, or some units were counted twice.

Remember too that OEE does not tell you whether the products can be sold. A machine with an OEE of 90% that makes things nobody ordered only fills the warehouse.

## OEE over several shifts

When shifts have different lengths, you cannot average their OEE. Add up the components first and then divide:

```sql
SELECT line,
       SUM(good_units * ideal_cycle_min) * 100.0 / SUM(planned_min) AS oee_pct
FROM shifts
GROUP BY line;
```

Take two shifts:

| Shift | Planned | Good units (ideal 1 min) | OEE |
|---|---|---|---|
| Monday | 450 | 360 | 80% |
| Saturday | 150 | 60 | 40% |

The average of the two rates is 60%. Calculated correctly, OEE is (360 + 60) / (450 + 150) = 70%, because the Saturday shift is much shorter and weighs less.

> [!TRY]
>
> Planned time is 400 minutes and the machine runs for 380. One unit ideally takes 0.5 minutes. The shift makes 570 units, 560 of them good. Calculate the three components and OEE, then say what to improve first.

> [!ANSWER]
>
> Availability = 380 / 400 = 95.0%. Performance = 0.5 × 570 / 380 = 75.0%. Quality = 560 / 570 = 98.2%. OEE = 0.5 × 560 / 400 = 70.0%.
>
> Improve speed first. In 380 minutes the machine could make 760 units but only made 570, so 190 units were lost while it was running. Look for short stops and slow settings before you think about buying another machine.

## In short

OEE is availability times performance times quality, and you can always check it with the short calculation. Losses from slow running are hard to see, so you have to calculate them. When you combine several shifts, add first and divide afterwards.
