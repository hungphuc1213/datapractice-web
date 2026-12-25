## Hướng giải

1. `DISTINCT ON (parcel_id) … ORDER BY parcel_id, attempt_no DESC` giữ dòng cuối.
2. Trên dòng đó, `attempt_no` cũng chính là số lần giao.
3. Kiểm tra: delivered + to_return + to_retry = parcels.

## Query tham khảo

```sql
WITH l AS (SELECT DISTINCT ON (parcel_id) parcel_id, hub, attempt_no, outcome FROM attempts ORDER BY parcel_id, attempt_no DESC)
SELECT hub, COUNT(*) AS parcels, COUNT(*) FILTER (WHERE outcome = 'delivered') AS delivered,
       COUNT(*) FILTER (WHERE outcome = 'failed' AND attempt_no = 3) AS to_return, COUNT(*) FILTER (WHERE outcome = 'failed' AND NOT attempt_no = 3) AS to_retry,
       ROUND(AVG(attempt_no), 2) AS attempts_per_parcel
FROM l GROUP BY hub ORDER BY hub;
```

## Lỗi thường gặp

- giữ lần giao đầu thay cho lần cuối
- đếm số lần thất bại thay vì số kiện

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
