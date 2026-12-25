# Quality and patient safety

A newspaper ranks two hospitals by mortality. Hospital A has 4.5%, hospital B has 2.3%. Readers conclude that it is better to avoid hospital A. But hospital A is the referral hospital of the whole region and takes the most severe cases.

Quality figures affect a hospital's reputation, the morale of its doctors and the choices of patients, so the comparison has to be fair. This lesson covers readmissions, rates per patient day, risk adjustment, and how to protect patients when you publish numbers.

## Readmission within 30 days

A patient who returns soon after discharge may have gone home too early, or may not have been told clearly how to take the medicine at home.

```formula
30-day readmission rate = discharges followed by an unplanned admission within 30 days ÷ discharges with a full 30 days of follow-up
```

This short definition contains four decisions:

| Question | Usual convention |
|---|---|
| Does a return to another department count? | Yes, it is the same patient |
| An admission arranged in advance, such as the next round of chemotherapy? | No, it is part of the treatment |
| Which department does it count for? | The one that discharged the patient |
| Discharges of last week? | Not yet, because 30 days have not passed |

If the data ends on 30 June, only use discharges up to 31 May. With June included, the rate falls artificially, and the most recent month always looks like progress. Patients who died during the stay do not belong in the denominator either.

## Rates per 1,000 patient days

The intensive care unit (ICU) has 12 infections and internal medicine has 9. To compare them, you need to know how long patients were exposed to the risk.

```formula
Rate = infections ÷ patient days × 1,000
```

The ICU has 2,500 patient days, so its rate is 4.8. Internal medicine has 5,000, so its rate is 1.8. The ICU is higher, which is no surprise: its patients are weaker and have more lines and tubes. So compare it with other ICUs rather than with internal medicine. For infections caused by catheters, the days on which a patient had a catheter are an even better denominator.

> [!WARNING] No infections does not always mean excellent
>
> A small ward has 300 patient days and no infection. At a usual rate of 2 per 1,000, only 0.6 infections were expected there anyway. Zero tells you almost nothing. Add the note "too few days" instead of handing out an award.

## Risk adjustment

Back to the two hospitals. Patients are grouped by their risk at admission. Across all hospitals the low-risk group has a mortality of 1% and the high-risk group 8%.

![Two hospitals with a different mix of patients](/lessons/hlc-quality-safety/riskmix.svg)

| | Low risk | High risk | Expected deaths | Observed deaths | Observed / expected |
|---|---|---|---|---|---|
| A | 400 | 600 | 4 + 48 = 52 | 45 | 0.87 |
| B | 900 | 100 | 9 + 8 = 17 | 23 | 1.35 |

```formula
Expected deaths = Σ (patients of the group × overall rate of the group)
O/E = observed deaths ÷ expected deaths
```

With such severe cases you would expect 52 deaths in hospital A, and there were 45. Hospital B had 23 where 17 were expected. The ranking turns around completely.

An O/E below 1 means better than expected. When the expected number is very small, for example below 5, a single case moves the ratio a lot, so you should not judge. The result also depends on how the risk is recorded. A hospital with more careful records has more "high-risk" patients and a better O/E. The ratio tells you where to look, and it is no proof that someone made a mistake.

## Protecting patients in a report

Health data is sensitive personal data. Removing the names is not enough, because date of birth, district and diagnosis together often identify a person.

![A hidden cell can be calculated from the total](/lessons/hlc-quality-safety/privacy.svg)

In a small district three people have epilepsy, and neighbours can guess who they are. So counts below 5 are usually shown as "<5". But if the table still shows the total of 69 and the other three numbers 14, 22 and 30, anyone can calculate 69 − 66 = 3. You have to hide a second cell, usually the smallest of the others.

A few habits help when you work with patient data:

- Ask only for the columns you really need. An age group is often enough instead of the date of birth.
- Use pseudonyms, and keep the table that links them to names somewhere else.
- Do not download the data to a private computer, send it through a chat app, or paste it into an AI tool that the hospital has not approved.

> [!TRY]
>
> Hospital C has 500 low-risk and 100 high-risk patients with 12 deaths. Use the overall rates of 1% and 8% to calculate the crude rate and O/E.

> [!ANSWER]
>
> The crude rate is 12 / 600 = 2.0%. The expected number is 500 × 1% + 100 × 8% = 13.
>
> O/E is 12 / 13 = 0.92, close to what was expected. The crude rate of 2.0% looks much better than the 4.5% of hospital A, but after the adjustment hospital A is slightly better.

## In short

For readmissions, wait for the full 30 days and leave out planned stays. For infections, divide by the days at risk. When you compare hospitals, compare the observed number with the number expected for their own patients. Before you publish, try to calculate the hidden cells yourself.
