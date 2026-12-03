-- Expected verdict: WA
-- Bug: UNION (DISTINCT) -> identical rentals inside the same table are lost
-- Bug (vi): UNION (DISTINCT) → mất các lượt thuê giống hệt nhau trong cùng bảng
SELECT station_id, rent_date, fare, 'app' AS channel FROM app_rentals
UNION
SELECT station_id, rent_date, fare, 'kiosk' AS channel FROM kiosk_rentals;
