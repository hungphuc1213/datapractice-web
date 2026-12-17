# Referral Chain: Inviter, Inviter's Inviter and Direct Referrals

> Topic: **Combining Tables: JOIN & UNION** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PedalGo**, a city bike-sharing company. Riders unlock bikes at docking stations with the PedalGo app; every ride is logged with its fare. PedalGo runs an invite-a-friend program: the `invited_by` column stores the `rider_id` of the rider who sent the invite. The Marketing team is designing a two-level bonus (the inviter and the inviter's own inviter both get free rides) and needs, for every rider, the two people above them in the invite chain and how many people they invited directly.

## Data

**`riders`**

| Column | Type | Description |
|---|---|---|
| `rider_id` | INTEGER | Rider ID (primary key) |
| `rider_name` | TEXT | Rider name |
| `home_district` | TEXT | Home district |
| `joined_on` | DATE | Date the rider joined PedalGo |
| `invited_by` | INTEGER | `rider_id` of the rider who invited this rider (FK → `riders.rider_id`), may be NULL or point to a rider that does not exist |

## Requirements

- Return **one row for every rider** in `riders`.
- `inviter_name` = name of the rider's inviter (the row whose `rider_id` = the rider's `invited_by`). NULL if `invited_by` is NULL or points to a `rider_id` that does not exist.
- `grand_inviter_name` = name of the **inviter's inviter**. NULL if the rider has no existing inviter, or if the inviter has no existing inviter.
- `direct_invite_count` = number of riders whose `invited_by` equals this rider's `rider_id`; `0` if they invited nobody.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `rider_id` | Rider ID |
| 2 | `rider_name` | Rider's name |
| 3 | `inviter_name` | Inviter's name, NULL if none |
| 4 | `grand_inviter_name` | Inviter's inviter's name, NULL if none |
| 5 | `direct_invite_count` | Number of riders this rider invited directly |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (12/12 rows)

| rider_id | rider_name | inviter_name | grand_inviter_name | direct_invite_count |
|---|---|---|---|---|
| 1 | Mira Okafor | NULL | NULL | 2 |
| 2 | Tobias Lind | Mira Okafor | NULL | 2 |
| 3 | Keiko Sato | Mira Okafor | NULL | 1 |
| 4 | Rafael Ortiz | Tobias Lind | Mira Okafor | 1 |
| 5 | Amara Nwosu | Tobias Lind | Mira Okafor | 0 |
| 6 | Jonas Weber | Rafael Ortiz | Tobias Lind | 1 |
| 7 | Lena Fischer | NULL | NULL | 1 |
| 8 | Omar Haddad | Lena Fischer | NULL | 0 |
| 9 | Priya Raman | NULL | NULL | 1 |
| 10 | Felix Brandt | Priya Raman | NULL | 0 |
| 11 | Sana Mir | Keiko Sato | Mira Okafor | 0 |
| 12 | Nora Quinn | Jonas Weber | Rafael Ortiz | 0 |

## Notes

- Join `riders` to itself several times with different aliases (e.g. `u` = rider, `r` = inviter, `rr` = inviter's inviter, `d` = direct invites). Each level must start from the previous level, not from the rider. Match people by `rider_id`, never by name.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
