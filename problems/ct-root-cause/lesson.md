# Finding the Root Cause

Fixing a symptom makes the problem come back. Root-cause tools push you past the first explanation to the cause you can actually act on.

## 1. Symptom vs cause

- **Symptom**: what you observe. "The dashboard is missing yesterday's data."
- **Cause**: why it happens. "The pipeline job failed after a platform incident."

Treating the symptom (manually refreshing the dashboard) works today and fails tomorrow.

## 2. 5WHY

Ask "why?" repeatedly — usually around five times — until you reach a cause that can be fixed by a process change.

![A 5 WHY chain](/lessons/ct-root-cause/five-whys.svg)

**Example: customer complaints about cashiers**

| Level | Answer |
|---|---|
| Problem | Customers complain that the cashier chats instead of answering their questions |
| Why 1 | The cashier does not pay attention to customers' requests at checkout |
| Why 2 | The cashier does not realise this behaviour annoys customers |
| Why 3 | Cashiers do not know what behaviour is appropriate; nobody showed them |
| Why 4 | They were not fully trained on the procedures; the probation review in the first 2 weeks was skipped |

- Solution **without** 5WHY: replace the cashier. (The next one will do the same.)
- Solution **with** 5WHY: review the training programme and tighten the probation assessment.

**Data example**: dashboard missing data → the source table was not updated → the raw data was not updated → the pipeline broke → a platform incident. Fix: alerting and retries on the pipeline, not a manual refresh.

Tips: base each "why" on evidence, not guesses; a problem may branch into several causes; stop when the cause is something you can control.

## 3. Fishbone diagram (Ishikawa, 6M)

Put the problem at the head and brainstorm causes along six bones:

![Fishbone diagram with 6M](/lessons/ct-root-cause/fishbone.svg)

| M | Example for "late deliveries" |
|---|---|
| **Man** (people) | Not enough drivers on weekends |
| **Machine** | Old routing software |
| **Method** | Orders batched only twice a day |
| **Material** | Packaging shortages |
| **Measurement** | Delivery time measured from shipping, not from order |
| **Mother nature** (environment) | Rainy season flooding |

A fishbone ensures you consider all categories before jumping to the favourite explanation; it pairs well with 5WHY on the most likely bones.

## 4. Pareto 80/20

Often about 80% of the effect comes from about 20% of the causes. Count complaints by reason, sort descending, and plot the cumulative %:

![Pareto chart of complaint reasons](/lessons/ct-root-cause/pareto.svg)

- "Late delivery" 45%, "wrong item" 25%, "damaged" 12%, others 18%.
- The top two reasons explain 70% — fix those first.

Pareto tells you **where to focus**; 5WHY and fishbone tell you **why**.

## Key takeaways

- Separate symptoms from causes; fix causes.
- 5WHY digs vertically to an actionable cause; fishbone scans causes across 6 categories.
- Pareto ranks causes so you focus on the vital few.
