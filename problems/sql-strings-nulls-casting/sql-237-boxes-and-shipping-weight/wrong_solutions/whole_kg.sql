-- Expected verdict: WA
-- Bug: rounds the weight up to a whole kilogram
-- Bug (vi): làm tròn khối lượng lên kg nguyên
WITH b AS (SELECT shipment_id, course_kits, kits_per_box, weight_kg, CEIL(course_kits::numeric / kits_per_box)::int AS boxes FROM shipments)
SELECT shipment_id, boxes, CEIL(weight_kg) AS billable_kg,
       ROUND(course_kits * 100.0 / NULLIF(boxes * kits_per_box, 0), 1) AS fill_rate FROM b ORDER BY shipment_id;
