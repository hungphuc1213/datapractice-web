# Beds and length of stay

Every evening the head nurse of internal medicine calls around the hospital for a free bed. The monthly report says that occupancy is 92%, so 8% should be free. Both are true, and this lesson explains why.

You will learn to count patients at midnight, calculate occupancy when stays cross the end of a month, read the length of stay, and work out how many beds a ward needs.

## Counting patients at midnight

Hospitals count the people in their beds at midnight, the **midnight census**. Each person who stays for one night counts as one **patient day**.

```formula
Patient days = sum of the midnight census over all nights of the period
```

The usual convention is to count the day of admission and not the day of discharge. Someone who arrives on the 10th and leaves on the 14th has stayed four nights, so that is four patient days.

The difficult part is stays that cross the end of a month. For June you only take the part that lies in June.

![Only the part of the stay in June counts](/lessons/hlc-beds-capacity/clip.svg)

| Patient | Admitted | Discharged | Nights in June |
|---|---|---|---|
| A | 28 May | 3 June | 2 |
| B | 10 June | 14 June | 4 |
| C | 27 June | 5 July | 4 |

If you only select patients admitted in June, you lose patient A. If you add up whole stays, you count four nights of May and four of July by mistake. In SQL you cut both ends with `GREATEST` and `LEAST`. Patients who are still in hospital have no discharge date, so treat them as staying until the end of the month.

```sql
SELECT SUM(LEAST(COALESCE(discharged_on, DATE '2026-07-01'), DATE '2026-07-01')
         - GREATEST(admitted_on, DATE '2026-06-01')) AS patient_days
FROM stays
WHERE admitted_on < DATE '2026-07-01'
  AND (discharged_on IS NULL OR discharged_on > DATE '2026-06-01');
```

## Bed occupancy

```formula
Bed occupancy = patient days ÷ (beds × days in the period)
```

A ward has 20 beds and 510 patient days in June. The occupancy is 510 / 600 = 85%, an average of 17 patients per night.

It is tempting to think that 100% is the most efficient. In reality patients do not arrive evenly, and a ward that is completely full cannot take a single emergency.

![Waiting for a bed grows quickly when a ward is nearly full](/lessons/hlc-beds-capacity/occupancy.svg)

The picture comes from a simple queueing model. Going from 80% to 85% makes the wait about 1.4 times as long. Going from 90% to 95% more than doubles it. The exact numbers differ between hospitals, but the shape of the curve is the same. That is why many places plan with about 85%.

A monthly average hides a lot as well. An occupancy of 92% can consist of weekends at 80% and weekdays at 100%, and that is why the head nurse is on the phone every evening. Look at the census day by day, and also report the number of days above 95%.

## Average length of stay

**ALOS** (average length of stay) is the average number of days that discharged patients spent in hospital.

Suppose nine patients stay for 4 days and one stays for 44. The average is 80 / 10 = 8 days, twice what almost everyone experienced. The median is still 4. If ALOS rises, look at the median first. If it has not moved, a few long stays are causing the change, and you should look at them one by one.

When you compare, only compare patients with the same reason for their stay. A ward with many hip replacements always has a higher ALOS than one with appendectomies.

## How many beds does the ward need?

```formula
Average patients per night = admissions per day × ALOS
Beds needed = average patients ÷ target occupancy, rounded up
```

With 5 admissions per day and stays of 4 days there are 20 patients on average. At a target occupancy of 85% the ward needs 20 / 0.85 = 23.5, so 24 beds.

If ALOS falls by half a day, there are 17.5 patients and 21 beds are enough. Half a day less is worth three beds without building anything. But this decision belongs to the doctors. When ALOS falls, watch the readmission rate too, because sending people home too early only moves the problem somewhere else.

## Well enough to go home, still in bed

The safest way to shorten the stay is to find the days on which patients no longer needed the hospital.

| Reason for a late discharge | Patients | Bed days |
|---|---|---|
| Waiting for papers | 22 | 30 |
| Waiting for a place in a care home | 5 | 45 |
| Waiting for transport | 9 | 10 |

Papers are the most frequent reason, but care homes take the most bed days. In total there are 85 days. Divided by the 30 days of the month, almost three beds are blocked every night.

> [!TRY]
>
> A ward has 12 beds. In June there are 90 admissions with an ALOS of 3.6 days. Calculate the occupancy and the beds needed at 85%. What if ALOS falls to 3.2 days?

> [!ANSWER]
>
> Patient days are 90 × 3.6 = 324. The occupancy is 324 / (12 × 30) = 90%.
>
> Each night there are 324 / 30 = 10.8 patients. The beds needed are 10.8 / 0.85 = 12.7, rounded up to 13, so one bed is missing.
>
> With an ALOS of 3.2 days there are 9.6 patients per night and the ward needs 11.3, so 12 beds. It has enough without buying one.

## In short

Count by night, include the day of admission but not the day of discharge, and cut off what lies outside the period. An average occupancy hides the overloaded days, and waiting grows very fast when a ward is nearly full. Read the median next to ALOS, and look for days spent waiting for papers or transport before you think about more beds.
