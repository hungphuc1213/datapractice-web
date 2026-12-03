-- Expected verdict: WA
-- Bug: Average over every ride (cancelled/refunded included)
-- Bug (vi): Tính trung bình trên mọi chuyến (kể cả bị hủy/hoàn tiền)
SELECT ride_id, rider_id, fare
FROM rides
WHERE ride_status = 'completed'
  AND fare > (SELECT AVG(fare) FROM rides);
