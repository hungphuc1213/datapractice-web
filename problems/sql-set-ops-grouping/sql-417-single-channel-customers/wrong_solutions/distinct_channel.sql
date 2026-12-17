-- Expected verdict: WA
-- Bug: lists every customer-channel pair, including customers of both channels
-- Bug (vi): liệt kê mọi cặp khách-kênh, kể cả khách dùng cả hai kênh
SELECT DISTINCT customer_id, channel AS only_channel FROM sales ORDER BY customer_id, only_channel;
