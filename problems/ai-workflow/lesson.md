# AI workflow and capstone

Three months after the whole department started using AI, the CFO asks, "What did we get out of it?" The team answers: 1,200 prompts a month. The CFO continues, "So how many hours did we save, and how many reports had to be redone?" The room goes quiet, because nobody knows.

In this last topic you turn what you have learned into a clear way of working: every step has an owner, metric definitions live in one place, and the value is measured in hours.

## A five-step process

| Step | What the AI does | What the person does |
|---|---|---|
| 1. Frame | Suggests clarifying questions | Fixes the decision and the definitions |
| 2. Draft | Writes SQL, code, an outline | Provides structure, grain, rules |
| 3. Validate | Suggests tests | Runs the tests, compares with the source |
| 4. Interpret | Drafts the summary | Checks every claim, adds context |
| 5. Publish | Formats, translates | Signs and answers for it |

![Five-step AI workflow](/lessons/ai-workflow/workflow.svg)

Follow one concrete request: "Is our return rate getting worse?"

1. While framing, AI asks whether to count by delivery month or by return month. You choose the delivery month, and only months that are at least 30 days old.
2. While drafting, you use the prompt template from the earlier lesson and get a query with two CTEs.
3. While verifying, the total of delivered orders matches the warehouse. You also calculate order 5512 by hand, and it is correct.
4. While interpreting, AI writes "returns are soaring". You change it to "from 11.8% to 12.4% in three months".
5. When publishing, the report states the definition, the period and your name.

It took 35 minutes instead of 90. The two decisions that mattered most, which month to count by and how to word the conclusion, were still yours.

## Keep metric definitions in one place

Two people ask AI about "active customers" and get two different numbers, because the model guesses a definition each time. There are three ways to prevent this, depending on the size of the team:

| Solution | What it is | Good for |
|---|---|---|
| Shared context file | A page with tables, metrics and traps | A small team, starting today |
| Semantic layer | Metrics defined once in the data platform | Many reports, many tools |
| RAG | Relevant documents are found first, then the model answers with sources | Policies, documentation |

If you have nothing yet, you can start today with a shared definition file and paste it into the prompt:

```prompt-good
Use only the definitions below. If the question needs another definition, stop and ask.
active_customer: at least 1 completed order in the last 90 days, test accounts excluded. Owner: CRM team. Version 2026-05.
net_revenue: completed orders minus refunds, in the month of delivery. Owner: Finance. Version 2026-03.

Question: [question]
Begin your answer with the definitions you used and their version.
```

## When AI works through several steps

An **agent** is an assistant that can use tools over several steps, such as reading tables, running queries and writing a report. It can do more, so it needs tighter limits. At the very least, give it a read-only account, limit the rows and the run time, log each step, and make it stop for approval before anything that cannot be undone.

It is easy to underestimate how quickly small errors add up. If each step is right 95% of the time, the chance that ten steps in a row are all right is 0.95¹⁰, about 60%. Put checks between the steps instead of leaving them all to the end.

## Which cases need a person?

A common approach uses the model's confidence and the amount of money involved:

```sql
CASE WHEN confidence < 0.60 THEN 'manual'
     WHEN confidence >= 0.90 AND amount < 5000000 THEN 'auto'
     ELSE 'review' END
```

`CASE` stops at the first condition that is true, so the order of the lines matters. Try it on three refund requests:

| Request | Confidence | Amount | Route | Reason |
|---|---|---|---|---|
| A | 0.96 | 300,000 | auto | Confident and small |
| B | 0.97 | 12,000,000 | review | Confident but expensive |
| C | 0.45 | 90,000 | manual | The model does not know |

Request B shows what the rule is for: large amounts always go through a person, however confident the model is.

You should also check whether a confidence of 0.90 really means about 90% correct. Take the golden set, keep the cases above 0.90, and count how many are right.

## Measure the real value

```formula
Time saved = manual time − time with AI − checking − rework
```

![Net time saved](/lessons/ai-workflow/net-time.svg)

Say a task takes 60 minutes by hand. With AI you spend 10 minutes on the prompt, 15 on checking and 5 on corrections. The saving is 30 minutes, not the 50 many people would report.

| Metric | Type | Why |
|---|---|---|
| Net hours saved | Result | Answers the question of the CFO |
| Share of tasks redone | Quality | Shows tasks that do not suit AI |
| Errors found after publication | Guardrail | Speed must not cost trust |
| Number of prompts sent | Vanity | Says nothing about value |

Calculate this for each type of task, because an overall figure can hide the places where AI slows people down:

| Task | Tasks per month | Net minutes per task | Hours per month |
|---|---|---|---|
| Draft SQL | 80 | +25 | +33 |
| Summaries | 60 | +10 | +10 |
| Forecast comments | 40 | −15 | −10 |

Overall the team saves 33 hours a month. If it stopped using AI for forecast comments, the figure would be 43.

## Capstone

In the final exercise you answer the CFO with data: which tasks should keep using AI and which should stop. You also write a three-sentence recommendation for the management team. The first sentence says what you recommend, the second gives two supporting numbers, and the last says what still needs checking, by whom and by when.

> [!TRY]
>
> A team uses AI to answer customer e-mails. By hand, one e-mail takes 8 minutes. With AI it takes 2 minutes to generate and 3 to proofread. One in ten has to be rewritten from scratch, which takes 8 minutes. How much is saved per e-mail on average?

> [!ANSWER]
>
> The average time with AI is 2 + 3 + 0.1 × 8 = 5.8 minutes. Each e-mail saves 8 − 5.8 = 2.2 minutes, about 27%.
>
> Without proofreading, the team would save another 3 minutes on paper. In return, one in every ten e-mails reaching customers would be a bad one.

## In short

AI drafts; people define, verify and sign. Metric definitions belong in one shared place. Put human review where a mistake costs the most, and when you report the benefit, count the hours that remain after checking and rework.
