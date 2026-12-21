-- Expected verdict: WA
-- Bug: || without COALESCE -> card_label is NULL when the model is missing
-- Bug (vi): || không có COALESCE → card_label là NULL khi thiếu dòng xe
WITH cleaned AS (
    SELECT driver_id,
           INITCAP(TRIM(REGEXP_REPLACE(full_name, '\s+', ' ', 'g'))) AS full_name,
           REPLACE(UPPER(TRIM(plate_number)), '.', '') AS plate,
           INITCAP(NULLIF(TRIM(REGEXP_REPLACE(vehicle_model, '\s+', ' ', 'g')), '')) AS vehicle_model
    FROM drivers
    WHERE home_city = 'Lumora'
)
SELECT driver_id, full_name, plate, vehicle_model, LENGTH(full_name) AS name_length,
       plate || ' - ' || vehicle_model AS card_label
FROM cleaned;
