-- Expected verdict: WA
-- Bug: no NULLIF -> a blank model becomes '' instead of NULL and the label loses 'Unknown'
-- Bug (vi): Không có NULLIF → dòng xe rỗng thành '' thay vì NULL và nhãn mất chữ 'Unknown'
SELECT driver_id,
       INITCAP(TRIM(REGEXP_REPLACE(full_name, '\s+', ' ', 'g'))) AS full_name,
       REPLACE(UPPER(TRIM(plate_number)), '.', '') AS plate,
       INITCAP(TRIM(REGEXP_REPLACE(vehicle_model, '\s+', ' ', 'g'))) AS vehicle_model,
       LENGTH(INITCAP(TRIM(REGEXP_REPLACE(full_name, '\s+', ' ', 'g')))) AS name_length,
       REPLACE(UPPER(TRIM(plate_number)), '.', '') || ' - '
         || COALESCE(INITCAP(TRIM(REGEXP_REPLACE(vehicle_model, '\s+', ' ', 'g'))), 'Unknown') AS card_label
FROM drivers
WHERE home_city = 'Lumora';
