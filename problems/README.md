# SQL problem set (PostgreSQL)

Đề được nhóm theo **topic**: `problems/<topic>/<slug>/`. Web hiển thị: Courses → SQL For Data Analysis → topic → danh sách đề → trang làm bài. Toàn bộ nội dung học viên thấy (title, statement, dataset) bằng **tiếng Anh**; dialect **PostgreSQL 16**.

Dataset là dữ liệu **hoàn toàn tự sáng tạo** (mỗi topic một doanh nghiệp giả: xe đạp công cộng PedalGo, cửa hàng thú cưng PawPantry, ứng dụng gọi xe ZipRide, sàn khóa học LearnLoop, nhạc số Melodia, đặt phòng StayNest, app học ngoại ngữ Fluentio), không dùng lại dataset của khóa học, sinh bằng các script trong `scripts/authoring/` (`gen_sql_datasets.py`, `gen_intro_to_sql.py`, `gen_aggregate_and_built_in_functions.py`, `gen_window_functions.py`, `gen_data_cleaning.py`, `gen_*_extra.py`) (seed cố định). **Không sửa CSV bằng tay/Excel**: Excel đổi ngày `2025-11-05` thành `11/5/2025` và làm hỏng file. Muốn đổi dữ liệu → sửa generator rồi chạy lại:

```bash
python scripts/authoring/gen_sql_datasets.py --root problems   # + các gen_*.py khác cho topic tương ứng
```

## Thêm topic / đề

1. Topic mới: tạo `problems/<topic-slug>/topic.yaml`:

   ```yaml
   slug: intro-to-sql            # = tên thư mục, kebab-case
   title: "SQL Basics: SELECT & Filtering"
   order: 0                      # thứ tự hiển thị, không trùng topic khác
   description: "SELECT, WHERE, ORDER BY, LIMIT and basic functions."
   ```

2. Đề mới: `problems/<topic-slug>/<type>-<NNN>-<slug>/` (số `NNN` duy nhất toàn repo), đủ `problem.yaml`, `statement.md`, `starter.sql`, `solution.sql`, `wrong_solutions/`, `data/{visible,sample_2,sample_3,hidden_1}/` (3 test công khai + 1 test ẩn chống hardcode).
3. Chạy `python scripts/validate_problems.py problems/` (cần `GRADER_PG_DSN`, xem README gốc).


> Topic **DDL & DML** (order 5) để sau: cần mở rộng bộ chấm để chạy câu lệnh ghi dữ liệu.






## 1. Introduction to SQL (`intro-to-sql/`)

SELECT, WHERE, comparison and logical operators, BETWEEN / IN / LIKE, NULL handling, DISTINCT, ORDER BY and LIMIT.

| Slug | Title | Difficulty | Skills |
|---|---|---|---|
| `sql-101-product-list-aliases` | Product List With Readable Column Aliases | easy | select, alias |
| `sql-102-unique-pet-category-pairs` | Distinct Pet Type × Category Pairs | easy | distinct, where |
| `sql-103-catalog-variety-counts` | Catalog Size: Row and Distinct Counts | easy | count, count-distinct, null-handling |
| `sql-104-large-suppliers-outside-coastal` | Large Suppliers Outside the Coastal Region | easy | where, comparison-operators, and |
| `sql-105-bird-and-fish-launches-2018-2022` | Bird and Fish Products Launched 2018 to 2022 | medium | between, or, operator-precedence |
| `sql-106-newsletter-eligible-products` | Products Eligible for the Newsletter Promo | medium | in, not-in, null-handling |
| `sql-107-names-starting-with-cat` | Product Names Starting With the Word "Cat" | medium | like, ilike, not-like, pattern-matching |
| `sql-108-missing-rating-or-stock` | Recent Products With Missing Rating or Stock | medium | is-null, or, operator-precedence |
| `sql-109-merchandiser-catalog-view` | Catalog Report for the Merchandising Team | hard | coalesce, order-by, nulls-last, alias |
| `sql-110-top5-rated-dog-products` | Top 5 Rated Dog Products (2019-2023) | hard | order-by, limit, top-n, between, is-null |

## 2. Master Aggregate & Built-in Functions (`aggregate-and-built-in-functions/`)

COUNT / SUM / AVG / MIN / MAX, GROUP BY and HAVING, CASE WHEN, conditional aggregation, and built-in date, string and math functions.

| Slug | Title | Difficulty | Skills |
|---|---|---|---|
| `sql-201-lumora-trips-in-one-row` | Trip KPI Summary in One Row | easy | count, sum, avg, min-max, null-handling |
| `sql-202-trips-by-city-and-tier` | Trips by City and Service Tier | easy | group-by, multiple-columns, coalesce |
| `sql-203-label-trip-punctuality` | Label Trips as On-Time or Late | easy | case-when, abs, null-handling |
| `sql-204-clean-driver-profiles` | Clean Up Driver Profiles | easy | string-functions, trim, initcap, replace, coalesce |
| `sql-205-high-earning-car-drivers` | High-Earning Car Drivers (WHERE vs HAVING) | medium | group-by, having, where, avg |
| `sql-206-trip-distance-bands` | Group Trips into Distance Bands | medium | case-when, bucketing, group-by, avg |
| `sql-207-trip-status-pivot-by-city` | Trip Status Breakdown by City | medium | conditional-aggregation, case-when, filter, nullif, safe-division |
| `sql-208-trip-calendar-and-cutoff` | Trip Date Parts and Bonus Cut-off | medium | date-functions, extract, interval, date-trunc, floor |
| `sql-209-zone-density-by-city` | Service Zone Density by City | hard | string-functions, math-functions, nullif, sqrt, group-by |
| `sql-210-common-words-in-trip-feedback` | Most Frequent Words in Trip Feedback | hard | string-functions, regexp-split-to-table, lower, count-distinct, having |

## 3. Joins & Unions (`joins-and-unions/`)

Combine tables with INNER, LEFT, FULL and SELF JOIN, handle NULLs from outer joins, and stack results with UNION / UNION ALL.

| Slug | Title | Difficulty | Skills |
|---|---|---|---|
| `sql-001-revenue-by-station-type` | Revenue by Station Type | easy | inner-join, group-by |
| `sql-002-riders-without-completed-ride` | Riders Without a Completed Ride | easy | left-join, anti-join, null-handling |
| `sql-003-fare-per-rider` | Total Fare for Every Rider | medium | left-join, coalesce, group-by |
| `sql-004-who-invited-whom` | Referral Pairs: Who Invited Whom | medium | self-join, left-join |
| `sql-005-combine-rental-channels` | Combine App and Kiosk Rentals | easy | union-all |
| `sql-006-active-rider-days` | Active Rider Days in January 2026 | easy | union-distinct, date-filter |
| `sql-007-maintenance-budget-vs-spend` | Maintenance Budget vs Actual Spend | medium | full-join, coalesce |
| `sql-301-revenue-for-every-district` | Revenue for Every District | medium | multi-table-join, right-join, coalesce, group-by |
| `sql-302-station-type-week-grid` | Weekly Revenue by Station Type (Pivot) | hard | cross-join, left-join, coalesce, date-functions |
| `sql-303-invite-chain` | Referral Chain: Inviter, Inviter's Inviter and Direct Referrals | hard | self-join, left-join, multi-level-hierarchy, group-by |

## 4. Subqueries & CTEs (`subqueries-and-ctes/`)

Scalar and correlated subqueries, multi-step logic with WITH (CTEs), and ranking with window functions.

| Slug | Title | Difficulty | Skills |
|---|---|---|---|
| `sql-008-above-average-fare` | Rides Above the Average Fare | easy | scalar-subquery, where |
| `sql-009-above-rider-average` | Rides Above the Rider's Own Average | medium | correlated-subquery, subquery-in-select |
| `sql-010-stations-above-avg-revenue` | Stations Above the Average Revenue | medium | cte, two-level-aggregation |
| `sql-011-top3-riders-rank` | Top 3 Riders by Fare (With Ties) | medium | multiple-cte, rank, ties |
| `sql-401-enrollments-of-data-learners` | All Enrollments of Data-Track Learners | easy | in-subquery, where, semi-join |
| `sql-402-learners-never-paid-for-design` | Learners Who Never Paid for a Design Course | easy | not-exists, anti-join, null-handling |
| `sql-403-enrollment-share-of-track` | Each Enrollment's Share of Its Track | easy | subquery-in-select, correlated-subquery, percentage |
| `sql-404-committed-learners-derived-table` | Highly Engaged Learners (Derived Table) | medium | derived-table, subquery-in-from, group-by, threshold |
| `sql-405-monthly-track-revenue-mom` | MoM Revenue Growth by Track | hard | multiple-cte, lag, generate-series, date-functions |
| `sql-406-top2-courses-per-track` | Top 2 Courses per Track (With Ties) | hard | multiple-cte, dense-rank, partition-by, ties |

## 6. Master Window Functions (`window-functions/`)

OVER / PARTITION BY / ORDER BY, running totals and moving averages, ROW_NUMBER / RANK / DENSE_RANK / NTILE, LAG / LEAD, FIRST_VALUE / LAST_VALUE and window frames.

| Slug | Title | Difficulty | Skills |
|---|---|---|---|
| `sql-601-streams-vs-catalog-average` | Each Song's Streams vs the Catalog Average | easy | window-function, over-empty, avg, min-max |
| `sql-602-streams-vs-genre-average` | Streams Gap vs the Genre Average | easy | window-function, partition-by, avg |
| `sql-603-three-ways-to-rank-ratings` | ROW_NUMBER vs RANK vs DENSE_RANK | easy | window-function, row-number, rank, dense-rank, ties, inner-join |
| `sql-604-years-between-track-releases` | Years Since the Artist's Previous Release | easy | window-function, lag, partition-by, null-handling |
| `sql-605-running-streams-per-artist` | Cumulative Streams per Artist | medium | window-function, running-total, window-frame, rows-between, partition-by, inner-join |
| `sql-606-top2-tracks-per-genre` | Top 2 Most-Streamed Tracks per Genre | medium | window-function, row-number, top-n-per-group, cte, partition-by, nulls-last |
| `sql-607-genre-streams-moving-average` | 3-Month Moving Average of Genre Streams | medium | window-function, moving-average, window-frame, rows-between, group-by, partition-by |
| `sql-608-longest-and-shortest-track` | Longest and Shortest Track of the Artist | medium | window-function, first-value, last-value, window-frame, partition-by |
| `sql-609-label-streams-ladder` | Record Labels Ranked by Streams | hard | window-function, lead, percent-of-total, count-over, cte, inner-join |
| `sql-610-indie-label-monthly-report` | Monthly Report for Signed Indie Artists | hard | window-function, running-total, lag, rank, window-frame, inner-join |

## 7. Data Cleaning in SQL (`data-cleaning/`)

Find and fix duplicates, inconsistent text, NULLs and invalid values, standardize categories and dates, and keep the first record per entity.

| Slug | Title | Difficulty | Skills |
|---|---|---|---|
| `sql-701-repeated-guest-names` | Find Duplicate Guest Names | easy | data-cleaning, duplicates, group-by, having, trim, lower |
| `sql-702-standardize-booking-status` | Standardize Booking Status | easy | data-cleaning, case-when, trim, lower, initcap, group-by |
| `sql-703-unify-guest-nationality` | Unify Guest Nationality Spellings | easy | data-cleaning, case-when, trim, lower, replace |
| `sql-704-fill-missing-guest-names` | Fill Missing Guest Names | easy | data-cleaning, coalesce, nullif, trim, initcap, null-handling |
| `sql-705-clean-nightly-rates-per-hotel` | Clean Nightly Rates per Hotel | medium | data-cleaning, case-when, left-join, coalesce, group-by, invalid-values |
| `sql-706-booking-data-quality-profile` | Data Quality Profile of Bookings | medium | data-cleaning, data-profiling, null-handling, nullif, trim, filter |
| `sql-707-first-booking-per-guest` | First Booking per Guest | medium | data-cleaning, deduplication, row-number, window-functions, tie-breaker |
| `sql-708-exact-duplicate-bookings` | Exact Duplicate Bookings | medium | data-cleaning, duplicates, group-by, having, string-agg, null-handling |
| `sql-709-parse-mixed-check-in-dates` | Parse Mixed-Format Check-In Dates | hard | data-cleaning, date-parsing, regex, case-when, make-date, cte |
| `sql-710-end-to-end-clean-bookings` | Clean Bookings Table, End to End | hard | data-cleaning, deduplication, row-number, case-when, date-parsing, cte |

## 8. Cohort & RFM Analysis (`cohort-and-rfm-analysis/`)

Customer analytics in SQL: monthly cohort retention and RFM scoring with date functions, CTEs and NTILE.

| Slug | Title | Difficulty | Skills |
|---|---|---|---|
| `sql-012-monthly-rider-retention` | Monthly Cohort Retention of Riders | hard | cohort, cte, date-functions |
| `sql-013-rider-rfm-scores` | Rider RFM Scores | hard | rfm, ntile, cte |
| `sql-501-first-paid-month` | First Paid Month per Learner | easy | cohort, data-cleaning, group-by, date-functions |
| `sql-502-new-learners-per-cohort` | New Paying Learners per Cohort Month | easy | cohort, cohort-size, cte, group-by |
| `sql-503-learner-month-number` | Months Since First Payment (Cohort Index) | easy | cohort, month-number, date-functions, cte |
| `sql-504-learner-rfm-raw-values` | Raw RFM Values of Paying Learners | easy | rfm, data-cleaning, snapshot-date, group-by |
| `sql-505-subscriber-retention-matrix` | Cohort Retention Matrix of Paying Learners (Month 0-3) | medium | cohort, retention, pivot, conditional-aggregation |
| `sql-506-install-day1-day7-retention` | Day-1 and Day-7 Retention of Install Cohorts | medium | cohort, retention, daily-cohort, left-join |
| `sql-507-learner-rfm-code` | RFM Code per Learner (NTILE Scores) | medium | rfm, ntile, window-functions, cte |
| `sql-508-learner-rfm-segments` | RFM Segment Summary | hard | rfm, segmentation, case-when, left-join, ntile |

## Lời giải sai sẽ bị bắt

Mỗi đề có `wrong_solutions/` (expected verdict = WA), dùng làm regression test cho checker.


**sql-101-product-list-aliases**
- `alias_on_wrong_column`: Puts stock_qty under pack_weight_g instead of weight_g
- `missing_aliases`: Selects the right columns but forgets the aliases -> wrong column names
- `select_star`: SELECT * -> returns every column instead of the four requested

**sql-102-unique-pet-category-pairs**
- `distinct_category_only`: Returns distinct categories only (pet_type column missing)
- `no_distinct`: Forgets DISTINCT -> the same pair appears several times
- `year_strictly_greater`: Uses launch_year > 2022 -> products launched in 2022 are lost

**sql-103-catalog-variety-counts**
- `count_star_for_rated`: COUNT(*) for rated_products -> products without reviews are counted
- `count_without_distinct`: COUNT(brand) for brand_count -> counts products, not different brands

**sql-104-large-suppliers-outside-coastal**
- `greater_or_equal`: Uses >= -> suppliers with exactly 200 employees slip in
- `missing_region_filter`: Forgets the region condition -> Coastal suppliers appear
- `or_instead_of_and`: OR instead of AND -> small non-Coastal suppliers appear too

**sql-105-bird-and-fish-launches-2018-2022**
- `exclusive_bounds`: Uses > 2018 AND < 2022 -> products from exactly 2018 or 2022 are lost
- `missing_parentheses`: No parentheses around the OR -> Fish products from any year leak in

**sql-106-newsletter-eligible-products**
- `not_in_drops_null_code`: Plain NOT IN -> products without a discount code (NULL) disappear
- `only_excludes_clearance`: Excludes 'CLEAR90' only -> STAFF50 products are kept
- `or_chain_precedence`: OR chain without parentheses -> the discount filter only applies to Small Pet products

**sql-107-names-starting-with-cat**
- `case_sensitive_like`: LIKE 'Cat %' (case-sensitive) -> misses 'CAT ...' and 'cat ...'
- `forgets_bundle_filter`: Forgets to exclude bundles
- `ilike_cat_percent`: ILIKE 'cat%' without the space -> catches Catnip/Catalina/Cats

**sql-108-missing-rating-or-stock**
- `and_instead_of_or`: AND instead of OR -> only products missing both values
- `equals_null`: Uses = NULL -> the condition is never true, 0 rows
- `missing_parentheses`: No parentheses -> older products with a NULL stock leak in

**sql-109-merchandiser-catalog-view**
- `order_by_raw_city`: Sorts by the raw origin_city column -> 'Unknown' rows end up last instead of in alphabetical position
- `rating_desc_nulls_first`: ORDER BY rating DESC without NULLS LAST -> unrated products come first in each city
- `stock_not_cleaned`: Forgets COALESCE on stock_qty -> NULL instead of 0

**sql-110-top5-rated-dog-products**
- `exclusive_year_bounds`: Uses > 2019 AND < 2023 -> products from 2019 and 2023 are lost
- `nulls_take_top_spots`: No NULL filter -> unrated products come first under DESC
- `tie_breaker_expensive_first`: Tie-breaker price DESC -> the wrong product wins a tie

**sql-201-lumora-trips-in-one-row**
- `avg_fare_null_as_zero`: COALESCE(fare, 0) inside AVG -> non-completed requests drag the average down
- `count_star_for_completed`: COUNT(*) used for completed_trips -> counts cancelled / no-show requests too
- `missing_city_filter`: forgets WHERE city = 'Lumora' -> summarises every city

**sql-202-trips-by-city-and-tier**
- `completed_count_star`: COUNT(*) used for trips_completed -> counts every request
- `status_filter_in_where`: filters completed trips in WHERE -> wrong trips_requested and groups without completed trips vanish
- `sum_without_coalesce`: SUM without COALESCE -> NULL instead of 0 for groups with no completed trip

**sql-203-label-trip-punctuality**
- `else_on_time_catches_null`: no NULL branch -> non-completed trips fall into ELSE 'On Time'
- `gap_without_abs`: gap without ABS -> negative values for early trips
- `greater_or_equal_late`: >= for Late -> on-time trips are labelled Late

**sql-204-clean-driver-profiles**
- `blank_model_not_null`: no NULLIF -> a blank model becomes '' instead of NULL and the label loses 'Unknown'
- `label_null_when_no_model`: || without COALESCE -> card_label is NULL when the model is missing
- `length_before_clean`: LENGTH of the raw full_name -> extra spaces are counted

**sql-205-high-earning-car-drivers**
- `count_includes_cancelled`: no status filter -> cancelled / no-show requests are counted as trips
- `missing_tier_filter`: forgets the car-tier filter -> Bike trips are included
- `strictly_greater_avg`: AVG(fare) > 12 -> drops drivers averaging exactly 12.00

**sql-206-trip-distance-bands**
- `medium_excludes_8`: distance_km < 8 for Medium -> exactly 8 km lands in Long
- `missing_status_filter`: forgets status = 'completed' -> cancelled / no-show requests inflate the Unknown band
- `null_distance_falls_into_very_long`: no NULL branch -> GPS-lost trips land in ELSE 'Very Long'

**sql-207-trip-status-pivot-by-city**
- `integer_division`: 100 * int / int -> the percentage is truncated to a whole number
- `pct_over_all_requests`: divides by all requests instead of completed trips
- `tipped_counts_zero_tip`: COUNT(tip) as tipped trips -> a 0.00 tip is counted as a tip

**sql-208-trip-calendar-and-cutoff**
- `dow_instead_of_isodow`: EXTRACT(DOW) -> Sunday becomes 0 instead of 7
- `integer_division_weeks`: integer division instead of FLOOR -> -5 days gives 0 weeks instead of -1
- `month_end_day_30_or_31`: month end = day 30 or 31 -> wrong for 28-day February and for the 30th of 31-day months

**sql-209-zone-density-by-city**
- `avg_of_zone_densities`: averages per-zone densities instead of dividing the two sums
- `count_case_else_zero`: COUNT(CASE ... ELSE 0 END) -> counts every zone, not only recent launches
- `no_collapse_splits_groups`: only TRIM + INITCAP (no whitespace collapse) -> 'Kessel  Bay' and 'Kessel Bay' become separate groups

**sql-210-common-words-in-trip-feedback**
- `length_greater_than_5`: LENGTH(word) > 5 -> drops 5-letter words
- `no_lower_case_split`: removes non a-z characters before LOWER -> capital letters are stripped ('Driver' -> 'river')
- `trip_count_without_distinct`: COUNT(trip_id) without DISTINCT -> repeated words / several comments per trip are counted many times

**sql-001-revenue-by-station-type**
- `left_join_keeps_orphan_station`: LEFT JOIN from rides -> an extra row with station_type = NULL for stations that do not exist
- `missing_status_filter`: Forgets to filter ride_status = 'completed'

**sql-002-riders-without-completed-ride**
- `ignore_status`: Ignores ride_status -> misses riders who only have cancelled/refunded rides
- `not_in_with_null`: NOT IN with a subquery that returns NULL -> 0 rows as soon as one rider_id is NULL
- `status_filter_in_where`: Puts ride_status = 'completed' in WHERE after the LEFT JOIN -> always 0 rows

**sql-003-fare-per-rider**
- `count_star`: COUNT(*) instead of COUNT(t.ride_id) -> riders without rides are counted as 1
- `inner_join_drops_riders`: INNER JOIN -> riders without rides disappear
- `no_coalesce`: No COALESCE -> total_fare is NULL instead of 0

**sql-004-who-invited-whom**
- `inner_self_join`: INNER JOIN -> riders without an inviter disappear
- `reversed_join_condition`: Reversed join condition (u.rider_id = r.invited_by) -> returns the people a rider invited, not their inviter

**sql-005-combine-rental-channels**
- `union_distinct`: UNION (DISTINCT) -> identical rentals inside the same table are lost

**sql-006-active-rider-days**
- `exclusive_month_end`: unlock_date < '2026-01-31' -> the last day of the month is lost
- `filter_only_second_select`: WHERE only on the second SELECT -> app unlocks outside January leak in
- `union_all_keeps_duplicates`: UNION ALL -> duplicate rows remain

**sql-007-maintenance-budget-vs-spend**
- `district_without_coalesce`: FULL JOIN but selects b.district_name -> NULL for districts that only exist in maintenance_spend
- `left_join_only`: LEFT JOIN -> districts that only have spend are lost
- `variance_null`: No COALESCE when computing variance -> NULL

**sql-301-revenue-for-every-district**
- `count_stations_without_completed`: districts LEFT JOIN stations LEFT JOIN rides, then COUNT(DISTINCT m.station_id) -> also counts stations with no completed ride
- `left_join_from_rides`: rides LEFT JOIN stations LEFT JOIN districts -> empty districts are lost and unmappable rides form a NULL district row
- `status_filter_in_where`: Puts ride_status = 'completed' in WHERE after the RIGHT JOIN -> districts without completed rides disappear

**sql-302-station-type-week-grid**
- `between_includes_next_monday`: ride_date BETWEEN week_start AND week_start + 7 -> a ride on the next Monday is counted in two weeks
- `count_star_on_empty_cells`: COUNT(*) after the LEFT JOIN -> an empty station_type-week cell gets ride_count = 1 instead of 0
- `status_filter_in_where`: ride_status = 'completed' in WHERE after the LEFT JOIN -> empty cells (and station types without completed rides) disappear

**sql-303-invite-chain**
- `count_star_invites`: COUNT(*) instead of COUNT(d.rider_id) -> riders who invited nobody get 1
- `grand_inviter_joined_on_rider`: Second self join uses u.invited_by instead of r.invited_by -> grand_inviter_name repeats the inviter
- `inner_join_grand_inviter`: INNER JOIN for the inviter's inviter -> riders whose inviter has no (existing) inviter disappear

**sql-008-above-average-fare**
- `avg_over_all_status`: Average over every ride (cancelled/refunded included)
- `outer_missing_status`: Forgets the ride_status filter in the outer query -> cancelled rides leak in

**sql-009-above-rider-average**
- `global_average`: Compares with the overall average instead of the rider's own average
- `greater_or_equal`: Uses >= -> riders with a single ride (fare = average) slip in
- `inner_avg_without_status`: The correlated subquery does not filter ride_status -> cancelled rides drag the average

**sql-010-stations-above-avg-revenue**
- `avg_includes_orphan_station`: Average computed from rides without joining stations -> unknown stations skew the average
- `compare_with_avg_ride_fare`: Compares station revenue with the average of a single ride (wrong aggregation level)

**sql-011-top3-riders-rank**
- `dense_rank`: DENSE_RANK -> too many riders at rank 3 when there is a tie above
- `limit_3`: ORDER BY ... LIMIT 3 -> riders tied at rank 3 are cut off
- `row_number`: ROW_NUMBER -> tied riders are cut off

**sql-401-enrollments-of-data-learners**
- `join_duplicates_enrollments`: INNER JOIN to the Data enrollments instead of IN -> enrollments are repeated for learners with several Data enrollments
- `only_data_enrollments`: Filters track in the outer query -> returns only the Data enrollments, not the full history
- `subquery_ignores_status`: The subquery does not filter status -> learners whose Data enrollments were all refunded slip in

**sql-402-learners-never-paid-for-design**
- `ignore_status`: Ignores status -> learners whose Design enrollments were all refunded are wrongly excluded
- `left_join_filter_in_where`: LEFT JOIN + WHERE track <> 'Design' -> Design buyers who also bought other tracks slip in
- `not_in_with_null`: NOT IN with a subquery that returns NULL (gift-code seats) -> 0 rows

**sql-403-enrollment-share-of-track**
- `integer_division`: 100 * paid_amount / total with integers -> the percentage is truncated (33 instead of 33.33)
- `overall_total_not_track`: Non-correlated subquery -> divides by the revenue of the whole marketplace, not of the track
- `total_includes_refunded`: The subquery does not filter status -> refunded enrollments inflate track_total

**sql-404-committed-learners-derived-table**
- `filter_amount_before_aggregation`: Puts paid_amount >= 200 on individual enrollments (WHERE) instead of on the aggregated total
- `gt_instead_of_gte`: total_paid > 200 -> learners who paid exactly 200 USD are lost
- `no_status_filter`: Forgets status = 'paid' -> refunded enrollments are counted and summed

**sql-405-monthly-track-revenue-mom**
- `includes_refunded_enrollments`: Forgets status = 'paid' -> refunded enrollments are counted as revenue
- `lag_without_partition`: LAG without PARTITION BY track -> the first month of a track takes the last month of the previous track
- `no_calendar_skips_empty_months`: No calendar -> months without sales are missing and LAG compares with an older month

**sql-406-top2-courses-per-track**
- `missing_partition_by`: DENSE_RANK without PARTITION BY track -> ranks courses across the whole marketplace
- `rank_instead_of_dense_rank`: RANK() -> after a tie at rank 1 the next course gets rank 3 and is dropped
- `share_of_top2_only`: Filters the top courses first, then sums -> share_pct is computed over the top courses only

**sql-601-streams-vs-catalog-average**
- `min_max_partitioned_by_genre`: MIN / MAX use PARTITION BY genre instead of OVER () -> per-genre extremes, not catalog-wide
- `missing_null_streams_filter`: Keeps tracks with a NULL monthly_streams
- `scalar_subquery_ignores_filter`: Catalog figures computed over the whole table (old tracks included) instead of the filtered rows

**sql-602-streams-vs-genre-average**
- `avg_over_whole_table`: Uses OVER () -> compares with the catalog average instead of the genre average
- `keeps_null_genre`: Forgets the genre filter -> untagged tracks form their own group
- `reversed_difference`: Difference computed as average minus streams (sign flipped)

**sql-603-three-ways-to-rank-ratings**
- `ignores_votes_rule`: Forgets the votes >= 50 rule -> extra tracks take positions
- `rank_and_dense_rank_swapped`: RANK and DENSE_RANK assigned to the wrong columns
- `tie_broken_by_title`: ROW_NUMBER tie-breaker on track_title instead of track_id

**sql-604-years-between-track-releases**
- `descending_order`: Orders by year DESC -> LAG returns the next (later) track and gaps become negative
- `first_gap_as_zero`: COALESCE turns the missing gap of the first track into 0 (NULL is not 0)
- `no_partition_by_artist`: Forgets PARTITION BY -> previous track taken from another artist

**sql-605-running-streams-per-artist**
- `default_range_frame`: ORDER BY month with the default RANGE frame -> rows of the same month all get the same total
- `missing_null_streams_filter`: Keeps rows with a NULL streams value
- `no_partition_by_artist`: Forgets PARTITION BY -> one running total across all artists

**sql-606-top2-tracks-per-genre**
- `global_limit_instead_of_per_genre`: ORDER BY ... LIMIT 2 -> top 2 of the whole catalog, not per genre
- `null_streams_sorted_first`: No NULL filter on monthly_streams -> NULLs sort first with DESC in PostgreSQL and take the top slots
- `rank_keeps_ties`: RANK instead of ROW_NUMBER -> more than 2 tracks when streams are tied

**sql-607-genre-streams-moving-average**
- `default_frame_cumulative_avg`: No frame -> cumulative average since the first month of the genre
- `no_partition_by_genre`: Forgets PARTITION BY genre -> the window mixes rows of different genres
- `range_by_calendar_months`: RANGE BETWEEN INTERVAL '2 months' PRECEDING -> calendar window, wrong when months are missing

**sql-608-longest-and-shortest-track**
- `ascending_order_swaps_ties`: Orders by length ASC and swaps the functions -> tie-breaker picks a different track on equal lengths
- `last_value_default_frame`: LAST_VALUE without a frame -> returns the current track instead of the shortest
- `missing_null_length_filter`: Keeps NULL lengths -> they sort first with DESC and become the 'longest' track

**sql-609-label-streams-ladder**
- `keeps_single_track_labels`: Forgets the 'at least 2 tracks' rule
- `lead_ascending_order`: Orders by streams ASC -> LEAD returns the next bigger track, drops are negative
- `pct_of_whole_catalog`: SUM(...) OVER () -> share of all signed tracks instead of the label

**sql-610-indie-label-monthly-report**
- `default_range_frame`: Cumulative sum ordered by month with the default RANGE frame -> rows of the same month get the same total
- `missing_label_filter`: Forgets the label IS NOT NULL rule -> independent Indie artists included
- `row_number_instead_of_rank`: ROW_NUMBER for streams_rank -> tied rows get different ranks

**sql-701-repeated-guest-names**
- `group_by_raw_name`: Groups by the raw guest_name -> 'Linh Pham' and 'LINH PHAM' are not seen as the same name
- `keeps_blank_names`: Does not drop NULL / blank names -> extra rows for the NULL group and the '' group
- `lower_without_trim`: LOWER without TRIM -> names that differ only by leading/trailing spaces are split

**sql-702-standardize-booking-status**
- `initcap_without_synonyms`: Only INITCAP(TRIM(booking_status)) -> 'Confirm', 'Canceled' and 'No Show' stay separate groups
- `lower_without_trim`: Maps LOWER(booking_status) without TRIM -> 'CONFIRMED ' and ' Confirmed' miss the mapping
- `missing_unknown_label`: Forgets the 'Unknown' rule -> NULL and blank statuses form their own groups

**sql-703-unify-guest-nationality**
- `dots_not_removed`: Does not remove dots -> 'K.R.' and 'V.N.' stay untouched
- `else_other`: Replaces every unmapped value with 'Other' instead of leaving it untouched
- `no_trim_before_mapping`: Normalizes without TRIM -> ' vietnam ' and ' KOREA, SOUTH' are not recognised

**sql-704-fill-missing-guest-names**
- `coalesce_only`: COALESCE without NULLIF -> blank names stay blank and are not flagged
- `no_initcap`: Forgets INITCAP -> 'marco bellini' and 'LINH PHAM' keep their wrong letter case
- `nullif_without_trim`: NULLIF(guest_name, '') without TRIM -> names made of spaces are not treated as blank

**sql-705-clean-nightly-rates-per-hotel**
- `coalesce_keeps_negatives`: COALESCE(nightly_rate, 0) only -> negative rates are still added to the total
- `inner_join_drops_unbooked_hotels`: INNER JOIN -> hotels without bookings disappear instead of showing zeros
- `zero_counted_as_invalid`: Treats a 0 rate (voucher night) as invalid

**sql-706-booking-data-quality-profile**
- `counts_present_values`: COUNT(NULLIF(TRIM(col), '')) -> counts the filled values instead of the missing ones
- `only_nulls_counted`: COUNT(*) - COUNT(col) -> blank text values (only spaces) are not counted as missing
- `trim_equals_empty_misses_null`: SUM(CASE WHEN TRIM(col) = '' ...) -> TRIM(NULL) = '' is not TRUE, so NULL text values are not counted

**sql-707-first-booking-per-guest**
- `keeps_null_guest`: Does not drop NULL guest_id -> an extra row for bookings without an account
- `rank_keeps_ties`: RANK() ordered by created_at only -> both bookings are kept when two share the earliest created_at
- `smallest_booking_id_first`: Treats the smallest booking_id as the first record -> late-arriving rows with an earlier created_at are missed

**sql-708-exact-duplicate-bookings**
- `groups_by_guest_and_hotel_only`: Groups by guest_id and hotel_id only -> different bookings of the same hotel count as duplicates
- `includes_created_at`: Also groups by created_at -> re-sent copies (a few seconds later) are not detected
- `normalized_text_not_exact`: Compares name / nationality / status after LOWER(TRIM()) -> rows that only differ in case or spaces are wrongly merged

**sql-709-parse-mixed-check-in-dates**
- `blank_marked_invalid`: Only NULL counts as missing -> blank (spaces only) dates are labelled 'invalid'
- `february_always_28_days`: Hard-codes 28 days for February -> leap days such as 2024-02-29 are marked invalid
- `slash_read_as_month_first`: Reads 'NN/NN/YYYY' as month/day/year -> 07/03/2025 becomes July 3 and 29/02/2024 becomes invalid

**sql-710-end-to-end-clean-bookings**
- `earliest_by_booking_id`: Keeps the smallest booking_id instead of the earliest created_at
- `negative_rate_kept`: COALESCE(nightly_rate, 0) only -> negative rates are not replaced by 0
- `partition_by_guest_only`: Deduplicates per guest instead of per (guest, hotel) -> other hotels booked by the same guest are lost

**sql-012-monthly-rider-retention**
- `cohort_includes_cancelled`: Cohort is based on every ride (cancelled included) -> riders land in the wrong cohort
- `count_rides_not_riders`: Counts rides instead of distinct riders
- `month_number_by_30_days`: month_number = days / 30 -> wrong at month boundaries (Jan 31 -> Feb 1 gives 0)

**sql-013-rider-rfm-scores**
- `no_cleaning`: Does not filter ride_status -> cancelled/refunded rides leak into R, F and M
- `recency_order_asc`: Orders recency ascending -> the most recent riders get score 1 (reversed)
- `snapshot_without_plus_one`: snapshot_date = MAX(ride_date) (forgets + 1 day) -> recency is off by one

**sql-501-first-paid-month**
- `amount_ge_zero`: Uses amount >= 0 -> a free promo code counts as the first purchase
- `gift_redemptions_kept`: Does not drop NULL learner_id -> an extra row for gift-code redemptions
- `no_payment_status_filter`: Forgets payment_status = 'paid' -> a refunded / failed payment made earlier becomes the first purchase

**sql-502-new-learners-per-cohort**
- `active_learners_per_month`: Counts distinct learners who paid in each month (active, not new learners)
- `count_purchases_in_first_month`: Counts the purchases made in the first month instead of learners
- `ignores_non_positive_amount`: Only filters payment_status and NULL learner -> promo codes / chargebacks decide the cohort

**sql-503-learner-month-number**
- `days_div_30`: month_number = days since the first purchase / 30 -> wrong at month boundaries
- `month_diff_ignores_year`: month_number = month - month only -> Dec 2025 -> Jan 2026 gives -11
- `one_row_per_purchase`: No DISTINCT -> one row per purchase instead of one row per active month

**sql-504-learner-rfm-raw-values**
- `frequency_distinct_days`: frequency = COUNT(DISTINCT purchased_at) -> two purchases on the same day count once
- `snapshot_from_raw_table`: snapshot_date = MAX(purchased_at) of the raw table + 1 -> a later failed / gift row shifts recency
- `snapshot_without_plus_one`: snapshot_date = MAX(purchased_at) (forgets + 1 day) -> recency off by one

**sql-505-subscriber-retention-matrix**
- `integer_division`: active * 100 / cohort_size with integers -> percentages are truncated (33 instead of 33.33)
- `month_diff_ignores_year`: month_number = month - month only -> Dec -> Jan activity is lost / misplaced
- `null_for_empty_month`: Pivots a long retention table with MAX(CASE ...) -> NULL instead of 0.00 when nobody was active

**sql-506-install-day1-day7-retention**
- `cohort_from_last_install`: Uses MAX(event_date) of installs -> learners who installed on a second device move to a later cohort
- `d7_within_window`: Day 7 = active on any day from day 1 to day 7 (rolling window instead of the exact day)
- `reinstall_counts_as_activity`: Treats every non-install event as activity -> a reinstall / uninstall on day 1 or day 7 counts as retained

**sql-507-learner-rfm-code**
- `f_tiebreak_without_monetary`: f_score ties broken by learner_id only (skips monetary ASC) -> different scores for equal frequency
- `keeps_non_positive_amounts`: Cleaning misses amount > 0 -> promo codes / chargebacks change F, M and the snapshot
- `recency_order_asc`: r_score ordered by recency_days ASC -> the most recent learners get 1 instead of 5

**sql-508-learner-rfm-segments**
- `at_risk_before_loyal`: Checks At Risk before Loyal Learners -> learners with r <= 2 and f >= 4 land in the wrong segment
- `count_star_on_left_join`: COUNT(*) after the LEFT JOIN -> empty segments show learner_count = 1
- `missing_empty_segments`: Groups the scored learners directly -> segments with 0 learners are missing

## Ghi chú cho checker / sync_problems.py

- `problem.yaml` khai báo `dialect: postgres` và `tables` (kiểu PostgreSQL từng cột). Checker load CSV theo schema này, không auto-detect.
- CSV: NULL = ô rỗng.
- PostgreSQL trả `NUMERIC` (Python `Decimal`) cho `SUM(bigint)`, `AVG(...)`, `ROUND(x, 2)`; normalize chuyển về float và so sánh với `float_tolerance`.
- Expected output không lưu trong repo: `sync_problems.py` chạy `solution.sql` trên PostgreSQL cho từng dataset.
- Hàm khác DuckDB hay gặp: `TO_CHAR(d, 'YYYY-MM')` (thay `strftime`), `date_a - date_b` = số ngày (thay `date_diff('day', ...)`), `d + 1` / `d + INTERVAL '1 day'`, `DATE_TRUNC` trả TIMESTAMP (cast `::date` khi cần), số tháng = `EXTRACT(YEAR ...) * 12 + EXTRACT(MONTH ...)`.
