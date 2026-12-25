# LLM foundations for analysts

On Monday morning Linh asks an AI assistant, "What was our revenue in May?" Two seconds later the answer arrives: 4.2 billion VND. The sentence is fluent and the number is precise. It is also invented, because nobody ever connected this assistant to the company's data.

This lesson explains why that happens. Once you know how a language model works, you can tell which tasks to hand over, which to keep, and why the numbers in a report should always come from the database.

## What does an LLM actually do?

A large language model (LLM) does something fairly simple: it continues text. It reads the whole conversation, picks a piece of text that is likely to come next, adds it, and repeats until the answer is complete.

![How an LLM produces an answer](/lessons/ai-llm-foundations/next-token.svg)

You do the same when someone says "The capital of France is...". Paris comes to mind without looking anything up. The model works in a similar way, using patterns learned from a huge amount of text.

Now try "Our revenue in May was...". The most plausible continuation is a number with a currency, because the model has seen thousands of sentences like that. It has never seen your sales table, so it produces a number with the right shape and no source. This is called a **hallucination**. The awkward part is that a wrong number is written just as confidently as a right one, so the tone tells you nothing.

Throughout this course we work by one principle: AI gets you to a draft quickly, and the evidence comes from the data.

## Five terms you will meet every day

| Term | Meaning | What it changes for you |
|---|---|---|
| Token | A piece of text, often part of a word | Length and price are counted in tokens |
| Context window | The most tokens the model can read at once | Paste the useful extract, not the 300-page file |
| Temperature | How much variety is allowed in the choice of words | Low for SQL and classification, higher for ideas |
| Knowledge cutoff | The date after which the model learned nothing | Give it the new rule or the new price yourself |
| System instructions | Permanent directions given before your message | A good place for your SQL dialect and metric definitions |

Tokens matter most because they decide the cost. In English, about 4 characters per token is a fair estimate, so a 2,000-character prompt is roughly 500 tokens. Vietnamese usually needs more for the same length, because accented words are cut into smaller pieces. When you need an exact figure, use the provider's token counter.

## Same question, different answers

Ask for the same query twice and you may get two versions. That is normal, since the generation has a random element. Two queries that look different can both be right, or both be wrong.

Comparing the two pieces of code therefore does not help much. It is safer to run both on a small table whose answer you already know, and compare the results.

## Two ways to use AI with data

You can ask the model for a number directly, or ask it to write code and let the database do the calculation. The two sound alike, but they are not equally reliable.

| | The model answers alone | The model writes code, a tool runs it |
|---|---|---|
| Example | "What is the average of these 500 numbers?" | "Write the SQL that computes the average" |
| Where the number comes from | Predicted text | The database |
| Can you repeat it? | No | Yes, the query is kept |
| Use it for | Wording, ideas, explanations | Every figure in a report |

![The model alone against the model with a database](/lessons/ai-llm-foundations/two-ways.svg)

For Linh's question, the right approach is to have the model write the query and let the database return the number:

```sql
-- The model drafts this. The database computes the number.
SELECT date_trunc('month', order_date)::date AS month,
       SUM(amount) AS revenue
FROM orders
WHERE status = 'completed'
GROUP BY 1
ORDER BY 1;
```

Now the revenue has a source and a clear definition (only `completed` orders), and any colleague can run it again.

## Which tasks should you hand over?

Before you delegate a task, ask yourself two questions: can I check the result quickly, and what does a mistake cost?

| | A mistake is cheap | A mistake is expensive |
|---|---|---|
| Easy to verify | Give it away: draft SQL, regex, chart titles | Give it away, then check everything: monthly report query |
| Hard to verify | Use it for ideas: brainstorming causes | Keep it: approving a loan, firing a supplier |

Take an ordinary morning. Rewriting an e-mail in a friendlier tone is safe to delegate, because one read tells you whether it works. SQL for a board report can be delegated too, with a full check before it goes out. Why customers left in June is harder: AI can only offer hypotheses, and you still have to test each one. Choosing which employee to let go should stay with people, because the consequences are serious and there is no real way to verify the answer.

## How is the cost calculated?

Providers charge separately for what you send (input) and what you receive (output), and output usually costs more.

```formula
Cost = input tokens × input price + output tokens × output price
```

Suppose each call sends 3,000 tokens and receives 500, at 2 USD per million input tokens and 10 USD per million output tokens. The input costs 3,000 × 2 / 1,000,000 = 0.006 USD and the output 500 × 10 / 1,000,000 = 0.005 USD, so 0.011 USD in total.

In practice some calls have to be repeated. For the real cost, divide the total by the number of answers you could use, not by the number of calls.

> [!TRY]
>
> You ask an assistant "Which store performed best last quarter?" without attaching any file. It replies: "Store B was the best with 12% growth, thanks to the loyalty programme." There are three problems with this answer. How many can you find?

> [!ANSWER]
>
> First, there is no source. You sent no data, so the store name and the 12% cannot come from your company. Second, "best" was never defined: it could mean revenue, growth or profit. Third, the cause is a guess, since nothing links the loyalty programme to the increase.
>
> A better request would be: "Write a SQL query that ranks stores by revenue growth, Q2 against Q1. The tables are... Ask me if a definition is missing."

## In short

An LLM predicts the next piece of text; it does not look up your figures, so a fluent answer can still be wrong. Let the model write the query and let the database calculate. Delegate what you can verify, and keep decisions about people and money for yourself.
