SELECT station_id, rent_date, fare, 'app' AS channel
FROM app_rentals

UNION ALL

SELECT station_id, rent_date, fare, 'kiosk' AS channel
FROM kiosk_rentals;
