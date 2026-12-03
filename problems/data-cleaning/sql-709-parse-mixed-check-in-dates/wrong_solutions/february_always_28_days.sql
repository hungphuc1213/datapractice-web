-- Expected verdict: WA
-- Bug: Hard-codes 28 days for February -> leap days such as 2024-02-29 are marked invalid
-- Bug (vi): Gán cứng 28 ngày cho tháng Hai → ngày nhuận như 2024-02-29 bị đánh dấu không hợp lệ
WITH trimmed AS (
    SELECT
        booking_id,
        check_in,
        TRIM(check_in) AS t
    FROM bookings
),

formats AS (
    SELECT
        *,
        CASE
            WHEN t ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$'
              OR t ~ '^[0-9]{4}[.][0-9]{2}[.][0-9]{2}$'  THEN 'ymd'
            WHEN t ~ '^[0-9]{2}/[0-9]{2}/[0-9]{4}$'      THEN 'dmy'
            WHEN t ~* '^[0-9]{1,2} [a-z]{3} [0-9]{4}$'   THEN 'd_mon_y'
        END AS fmt
    FROM trimmed
),

parts AS (
    -- the regex already guarantees that every substring cast below is a number
    SELECT
        *,
        CASE fmt
            WHEN 'ymd'     THEN substr(t, 1, 4)::INT
            WHEN 'dmy'     THEN substr(t, 7, 4)::INT
            WHEN 'd_mon_y' THEN split_part(t, ' ', 3)::INT
        END AS y,
        CASE fmt
            WHEN 'ymd'     THEN substr(t, 6, 2)::INT
            WHEN 'dmy'     THEN substr(t, 4, 2)::INT
            WHEN 'd_mon_y' THEN array_position(
                ARRAY['jan', 'feb', 'mar', 'apr', 'may', 'jun',
                      'jul', 'aug', 'sep', 'oct', 'nov', 'dec'],
                LOWER(split_part(t, ' ', 2)))
        END AS m,
        CASE fmt
            WHEN 'ymd'     THEN substr(t, 9, 2)::INT
            WHEN 'dmy'     THEN substr(t, 1, 2)::INT
            WHEN 'd_mon_y' THEN split_part(t, ' ', 1)::INT
        END AS d
    FROM formats
),

parsed AS (
    -- nested CASE: make_date is only reached once year / month / day are known to be valid
    SELECT
        *,
        CASE
            WHEN y IS NULL OR m IS NULL OR d IS NULL                   THEN NULL
            WHEN y NOT BETWEEN 2000 AND 2099 OR m NOT BETWEEN 1 AND 12 THEN NULL
            WHEN d BETWEEN 1 AND (CASE WHEN m = 2 THEN 28 ELSE EXTRACT(DAY FROM make_date(y, m, 1) + INTERVAL '1 month - 1 day') END)
                THEN make_date(y, m, d)
        END AS check_in_date
    FROM parts
)

SELECT
    booking_id,
    check_in,
    check_in_date,
    CASE
        WHEN t IS NULL OR t = ''   THEN 'missing'
        WHEN check_in_date IS NULL THEN 'invalid'
        ELSE 'valid'
    END AS date_status
FROM parsed;
