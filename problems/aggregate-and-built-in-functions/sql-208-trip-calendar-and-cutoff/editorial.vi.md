## Hướng làm

1. Ép timestamp sang ngày bằng `requested_at::date`.
2. `EXTRACT(ISODOW FROM ts)` trả về Thứ Hai = 1 ... Chủ Nhật = 7 (khác DOW, nơi Chủ Nhật = 0); 6 và 7 là cuối tuần.
3. Đầu tháng: `DATE_TRUNC('month', ts)::date`. Cuối tháng: đầu tháng + 1 tháng - 1 ngày, đem so với ngày đặt chuyến.
4. Tính toán ngày: `date + INTERVAL '14 days'` cho ngày trả tiền, `DATE '2026-03-15' - date` cho số ngày chẵn, và `FLOOR(days / 7.0)` cho số tuần (FLOOR làm tròn số âm xuống, ví dụ -5 ngày → -1 tuần).

## Câu truy vấn mẫu

```sql
SELECT
    trip_id,
    requested_at::date                                               AS request_date,
    EXTRACT(ISODOW FROM requested_at)::int                           AS iso_weekday,
    CASE WHEN EXTRACT(ISODOW FROM requested_at) IN (6, 7)
         THEN 'Weekend' ELSE 'Weekday' END                           AS day_type,
    EXTRACT(HOUR FROM requested_at)::int                             AS request_hour,
    DATE_TRUNC('month', requested_at)::date                          AS month_start,
    CASE WHEN requested_at::date = (DATE_TRUNC('month', requested_at)
                                    + INTERVAL '1 month' - INTERVAL '1 day')::date
         THEN 'Yes' ELSE 'No' END                                    AS is_month_end,
    (requested_at::date + INTERVAL '14 days')::date                  AS payout_date,
    DATE '2026-03-15' - requested_at::date                           AS days_to_cutoff,
    FLOOR((DATE '2026-03-15' - requested_at::date) / 7.0)::int       AS weeks_to_cutoff
FROM trips
WHERE city = 'Lumora'
ORDER BY requested_at, trip_id;
```

## Lỗi thường gặp

- EXTRACT(DOW) → Chủ Nhật thành 0 thay vì 7
- Chia số nguyên thay vì FLOOR → -5 ngày ra 0 tuần thay vì -1
- Cuối tháng = ngày 30 hoặc 31 → sai với tháng Hai 28 ngày và ngày 30 của tháng 31 ngày

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
