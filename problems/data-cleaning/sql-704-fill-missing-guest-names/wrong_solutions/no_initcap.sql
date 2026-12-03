-- Expected verdict: WA
-- Bug: Forgets INITCAP -> 'marco bellini' and 'LINH PHAM' keep their wrong letter case
-- Bug (vi): Quên INITCAP → 'marco bellini' và 'LINH PHAM' giữ nguyên chữ hoa thường sai
SELECT
    booking_id,
    COALESCE(NULLIF(TRIM(guest_name), ''), 'Unknown Guest') AS guest_name,
    CASE WHEN NULLIF(TRIM(guest_name), '') IS NULL THEN 1 ELSE 0 END AS name_filled
FROM bookings;
