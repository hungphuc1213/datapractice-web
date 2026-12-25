## Hướng giải

1. Trừ hai timestamp sẽ ra một interval. `EXTRACT(EPOCH FROM …) / 60` đổi nó sang phút.
2. Hàm phân vị bỏ qua NULL, còn `COUNT(*)` thì không.

## Query tham khảo

```sql
WITH w AS (SELECT v.level, t.target_min, EXTRACT(EPOCH FROM v.seen_at - v.arrived_at) / 60 AS wait_min FROM visits v JOIN targets t ON t.level = v.level)
SELECT level, COUNT(*) AS arrivals, ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY wait_min)::numeric, 1) AS median_wait,
       ROUND(PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY wait_min)::numeric, 1) AS p90_wait, ROUND(COUNT(*) FILTER (WHERE wait_min <= target_min) * 100.0 / COUNT(*), 1) AS within_target_pct,
       COUNT(*) FILTER (WHERE wait_min IS NULL) AS left_without_being_seen
FROM w GROUP BY level ORDER BY level;
```

## Lỗi thường gặp

- lấy trung bình làm mức chờ điển hình
- bỏ qua người đã bỏ về: những ca tệ nhất lại làm con số đẹp lên

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
