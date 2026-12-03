## Hướng làm

1. CTE 1: tổng cước hoàn thành của mỗi khách (bỏ qua `rider_id` NULL).
2. CTE 2: join tên khách và xếp hạng bằng `RANK() OVER (ORDER BY total_fare DESC)`.
3. `RANK` cho các tổng bằng nhau cùng hạng và bỏ qua số tiếp theo (1, 2, 2, 4); `DENSE_RANK` không bỏ qua, còn `ROW_NUMBER` phân định tùy ý.
4. Giữ `fare_rank <= 3`. Đừng dùng `LIMIT 3`: các khách đồng hạng 3 sẽ bị cắt mất.

## Câu truy vấn mẫu

```sql
WITH rider_fares AS (
    SELECT
        rider_id,
        SUM(fare) AS total_fare
    FROM rides
    WHERE ride_status = 'completed'
      AND rider_id IS NOT NULL
    GROUP BY rider_id
),

ranked_riders AS (
    SELECT
        rf.rider_id,
        p.rider_name,
        rf.total_fare,
        RANK() OVER (ORDER BY rf.total_fare DESC) AS fare_rank
    FROM rider_fares rf
    INNER JOIN riders p
        ON rf.rider_id = p.rider_id
)

SELECT
    rider_id,
    rider_name,
    total_fare,
    fare_rank
FROM ranked_riders
WHERE fare_rank <= 3;
```

## Lỗi thường gặp

- DENSE_RANK → quá nhiều khách ở hạng 3 khi có bằng nhau ở phía trên
- ORDER BY ... LIMIT 3 → khách đồng hạng 3 bị cắt mất
- ROW_NUMBER → khách đồng hạng bị cắt mất

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
