# Appointments and waiting time

This morning 9 patients did not come to the dermatology clinic of Lam Giang Hospital. The doctor sat waiting, while a new patient on the phone was told that the next free appointment is in three weeks. On the same day the clinic had too many places and too few.

This lesson shows you how to measure no-shows, calculate how many extra bookings are possible, report waiting time so that readers understand what patients really go through, and find out why a queue grows although there are enough doctors over the day.

## The no-show rate

A **no-show** is a patient with an appointment who neither comes nor lets the clinic know.

```formula
No-show rate = missed visits ÷ (appointments booked − cancelled in time)
```

The clinic has 45 appointments, 5 patients cancel in time, 40 are expected and 9 do not come. The no-show rate is 9 / 40 = 22.5%. Appointments cancelled in time are not in the denominator, because the slot could be given to someone else. If you divide by 45 anyway, you get 20% and the number looks better than reality.

![The earlier the booking, the more often it is missed](/lessons/hlc-patient-access/leadtime.svg)

Split by how far ahead the visit was booked, the reason becomes fairly clear. Appointments made on the same day or the day before are missed in 6% of cases, those made more than two weeks ahead in 29%. People forget, feel better, or have seen another doctor.

Three measures usually help: a reminder one or two days before, a link in the message to cancel with one tap, and some slots kept free for short-notice bookings. The second one raises the number of cancellations, and that is good, because the slot comes back in time.

## How many extra bookings?

If patients still stay away after a reminder, the clinic can accept more bookings than it has slots.

```formula
Bookings to accept = slots ÷ (1 − no-show rate), rounded down
```

With 40 slots and a rate of 22.5% you accept 40 / 0.775 = 51.6, rounded down to 51. On average 51 × 0.775 = 39.5 patients will come.

Many people simply add 9 bookings for the 9 missing patients and get 49. That still leaves slots empty, because some of the extra patients stay away as well.

The 39.5 is an average. On some days 45 patients come and the clinic has to work longer. So agree with the doctors beforehand how much overload is acceptable, and do not overbook long examinations or seriously ill patients.

## Reporting waiting time

Here are the waiting times of ten patients in minutes:

5, 8, 10, 12, 15, 18, 20, 25, 60, 127

| Measure | Result | What it tells you |
|---|---|---|
| Average | 30 minutes | Eight of the ten waited less than this |
| Median | 16.5 minutes | What a typical patient experiences |
| 90th percentile | 67 minutes | Ten percent waited even longer |

The average describes nobody. A good report gives the median for the typical experience and the 90th percentile for the unlucky ones. Most complaints come from the second group.

You also have to count the people who left before they saw a doctor. They have no waiting time in the data, so calculations skip them silently. As a result, the more people give up after a long wait, the better the average looks. Report their number separately, and keep them in the denominator when you calculate the share seen on time.

```sql
SELECT level,
       PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY wait_min) AS median_wait,
       PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY wait_min) AS p90_wait,
       COUNT(*) FILTER (WHERE wait_min <= target_min) * 100.0
         / COUNT(*) AS within_target_pct      -- COUNT(*) includes those who left
FROM waits
GROUP BY level;
```

In the emergency room patients are sorted by urgency, which is called **triage**. Each level has its own target, for example 10 minutes for the most severe and 90 minutes for the mildest. Do not mix the levels: the overall average improves just because there were many mild cases that day.

## Why does the queue grow?

The outpatient clinic has three doctors who each see four patients per hour, 12 patients in total. From 8:00 to 16:00, 90 patients arrive and 96 could be treated. Over the day that is enough, and yet the corridor is full at 11 o'clock.

![Arrivals and queue by hour](/lessons/hlc-patient-access/queue.svg)

In the first three hours 16, 19 and 17 patients arrive, always more than 12. Every hour passes a few people on to the next one, and by 11 o'clock 16 are waiting. At 12 patients per hour, the last one in the queue still waits about 80 minutes. The queue only shrinks when fewer people come in the afternoon.

Free time at 15:00 does not help anyone who came at 9:00. That is why you need the data by hour. Moving part of the appointments to the afternoon, or one more doctor from 8 to 11, helps far more here than hiring someone for the whole day.

> [!TRY]
>
> A clinic has 60 appointments, 6 are cancelled in time and 48 patients come. It has 50 slots per day. Calculate the no-show rate and the number of bookings to accept.

> [!ANSWER]
>
> 60 − 6 = 54 patients were expected and 6 did not come. The no-show rate is 6 / 54 = 11.1%.
>
> The number of bookings is 50 / (1 − 0.111) = 56.25, rounded down to 56. On average about 49.8 patients come, which just fits the 50 slots.

## In short

Leave appointments that were cancelled in time out of the no-show rate. Calculate extra bookings with a division and round down. Waiting time needs the median, the 90th percentile and the number of people who left. When a queue grows, compare arrivals with capacity by hour, not by day.
