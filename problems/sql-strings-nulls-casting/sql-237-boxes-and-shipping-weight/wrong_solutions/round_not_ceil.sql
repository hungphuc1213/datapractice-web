-- Expected verdict: WA
-- Bug: ROUND instead of CEIL: 13 / 6 = 2.17 gives 2 boxes
-- Bug (vi): ROUND thay vì CEIL: 13 / 6 = 2.17 ra 2 thùng
WITH b AS (SELECT shipment_id, course_kits, kits_per_box, weight_kg, ROUND(course_kits::numeric / kits_per_box)::int AS boxes FROM shipments)
SELECT shipment_id, boxes, CEIL(weight_kg * 2) / 2 AS billable_kg,
       ROUND(course_kits * 100.0 / NULLIF(boxes * kits_per_box, 0), 1) AS fill_rate FROM b ORDER BY shipment_id;
