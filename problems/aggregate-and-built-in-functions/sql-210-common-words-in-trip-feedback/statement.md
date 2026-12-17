# Most Frequent Words in Trip Feedback

> Topic: **Aggregation & Built-in Functions** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at ZipRide, a fictional ride-hailing company. After a trip, riders can send free-text feedback, stored in `trip_feedback`. The quality team wants to find the words riders use most often, to build a simple feedback dashboard.

## Data

**`trip_feedback`**

| Column | Type | Description |
|---|---|---|
| `feedback_id` | INTEGER | Feedback ID (primary key) |
| `trip_id` | INTEGER | Trip the feedback is about (a trip can receive several feedback messages) |
| `channel` | TEXT | `'app'` / `'email'` |
| `comment` | TEXT | Free-text comment typed by the rider: mixed case, punctuation, extra spaces; may be NULL |

## Requirements

- Split every `comment` into **words**: words are separated by one or more whitespace characters. NULL comments contribute no words.
- Clean each word: convert it to **lower case**, then remove every character that is not a letter `a`–`z` (e.g. `'Driver,'` → `'driver'`, `'Air-con'` → `'aircon'`, `'10'` → `''`).
- Keep only cleaned words with **at least 5 letters** (`LENGTH(word) >= 5`).
- For each word:
  - `occurrences`: how many times the word appears across all comments (a word repeated inside one comment counts each time).
  - `trip_count`: number of **distinct trips** (`trip_id`) whose feedback contains the word (several comments about the same trip count once).
- Keep only words that appear in the feedback of **at least 2 different trips**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `word` | Cleaned lower-case word |
| 2 | `occurrences` | Total appearances |
| 3 | `trip_count` | Distinct trips whose feedback contains it |

**Sorting:** `occurrences` descending, then `trip_count` descending, then `word` ascending.

## Example output on the sample data (10/10 rows)

| word | occurrences | trip_count |
|---|---|---|
| driver | 6 | 5 |
| smooth | 4 | 3 |
| clean | 2 | 2 |
| driving | 2 | 2 |
| music | 2 | 2 |
| pickup | 2 | 2 |
| polite | 2 | 2 |
| route | 2 | 2 |
| seats | 2 | 2 |
| strange | 2 | 2 |

## Notes

- `regexp_split_to_table(text, '\s+')` (or `string_to_table`) returns one row per piece; leading/trailing spaces can produce empty pieces.
- `regexp_replace(text, '[^a-z]', '', 'g')` removes unwanted characters.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
