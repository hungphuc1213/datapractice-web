WITH b AS (
    SELECT shipment_id, course_kits, kits_per_box, weight_kg,
           CEIL(course_kits::numeric / kits_per_box)::int AS boxes
    FROM shipments
)
SELECT
    shipment_id,
    boxes,
    CEIL(weight_kg * 2) / 2                                          AS billable_kg,
    ROUND(course_kits * 100.0 / NULLIF(boxes * kits_per_box, 0), 1)  AS fill_rate
FROM b
ORDER BY shipment_id;
