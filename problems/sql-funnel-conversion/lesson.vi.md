# Funnel & conversion

Funnel (phễu) mô tả hành trình của người dùng qua một chuỗi bước: vào trang → xem sản phẩm → thêm giỏ → thanh toán → mua. Phân tích funnel trả lời "khách rơi ở đâu nhiều nhất?" và là việc hằng ngày của Data Analyst ở công ty e-commerce, fintech hay app.

Bảng ví dụ `events` (mỗi sự kiện một dòng):

| user_id | event_time | event |
|---|---|---|
| 1 | 2026-02-01 09:00 | visit |
| 1 | 2026-02-01 09:03 | view_product |
| 1 | 2026-02-01 09:03 | view_product |
| 1 | 2026-02-01 09:10 | add_to_cart |
| 2 | 2026-02-01 10:00 | visit |
| 3 | 2026-01-31 06:00 | add_to_cart |
| 3 | 2026-02-01 11:00 | visit |

## 1. Đếm người, không đếm sự kiện

Người dùng có thể xem sản phẩm nhiều lần. Funnel đếm **số người khác nhau** đạt mỗi bước:

```sql
WITH steps(step_no, step) AS (
    VALUES (1, 'visit'), (2, 'view_product'), (3, 'add_to_cart'), (4, 'checkout'), (5, 'purchase')
)
SELECT s.step_no, s.step, COUNT(DISTINCT e.user_id) AS users
FROM steps s
LEFT JOIN events e ON e.event = s.step
GROUP BY s.step_no, s.step
ORDER BY s.step_no;
```

Bảng `steps` (tạo bằng `VALUES`) cố định thứ tự các bước và bảo đảm bước chưa ai tới vẫn có dòng với số 0.

## 2. Tỉ lệ chuyển đổi

- **Step conversion**: người ở bước này / người ở bước ngay trước → `LAG(users) OVER (ORDER BY step_no)`.
- **Overall conversion**: người ở bước này / người ở bước đầu → `FIRST_VALUE(users) OVER (ORDER BY step_no)`.
- **Drop-off**: 100% − step conversion.

Luôn chia bằng `100.0` và `NULLIF(mẫu, 0)`.

## 3. Funnel có thứ tự

Funnel đơn giản chỉ hỏi "có làm bước này không". Funnel **có thứ tự** đòi hỏi bước sau xảy ra sau bước trước. User 3 ở trên có `add_to_cart` trước cả `visit` (mở lại giỏ hàng đã lưu): funnel có thứ tự không tính.

```sql
WITH f AS (
    SELECT user_id,
           MIN(event_time) FILTER (WHERE event = 'visit')        AS t_visit,
           MIN(event_time) FILTER (WHERE event = 'view_product') AS t_view,
           MIN(event_time) FILTER (WHERE event = 'add_to_cart')  AS t_cart
    FROM events
    GROUP BY user_id
)
SELECT COUNT(t_visit)                                        AS visited,
       COUNT(*) FILTER (WHERE t_view >= t_visit)             AS viewed,
       COUNT(*) FILTER (WHERE t_view >= t_visit AND t_cart >= t_view) AS carted
FROM f;
```

Pivot mỗi người thành một dòng với thời điểm đầu tiên của từng bước, rồi so sánh các mốc. So sánh với NULL không đúng, nên người chưa tới bước nào tự bị loại.

## 4. Thời gian chuyển đổi

```sql
EXTRACT(EPOCH FROM first_purchase - first_visit) / 3600 AS hours_to_buy
```

Thời gian chuyển đổi thường lệch phải (vài người mất nhiều ngày), nên báo cáo **trung vị** (`PERCENTILE_CONT(0.5)`) thay cho trung bình.

## 5. Chuyển đổi trong một cửa sổ thời gian

"Mua trong 7 ngày đầu" cần một mốc rõ ràng:

```sql
JOIN events e ON e.user_id = u.user_id
             AND e.event = 'purchase'
             AND e.event_time < u.signup_date + 7   -- hết ngày thứ 7
```

`signup_date + 7` là 0 giờ ngày thứ 8, nên `<` giữ trọn 7 ngày. Chọn mốc cửa sổ trước khi so sánh các cohort, nếu không cohort mới (chưa đủ 7 ngày) sẽ trông tệ hơn thực tế.

## 6. Dãy ngày với generate_series

Biểu đồ theo ngày cần cả ngày không có đơn:

```sql
WITH cal AS (
    SELECT generate_series(DATE '2026-03-01', DATE '2026-03-14', INTERVAL '1 day')::date AS day
)
SELECT c.day, COUNT(e.user_id) AS purchases
FROM cal c
LEFT JOIN events e ON e.event = 'purchase'
                  AND e.event_time >= c.day AND e.event_time < c.day + 1
GROUP BY c.day
ORDER BY c.day;
```

Mọi điều kiện lên `events` phải nằm trong `ON`; đặt ở WHERE sẽ xóa các ngày trống.

## 7. Mẫu số đúng

Tỉ lệ chuyển đổi theo kênh = người mua / **mọi người của kênh**. LEFT JOIN từ bảng `users` (mẫu số) sang tập người mua (`SELECT DISTINCT user_id … WHERE event = 'purchase'`), để kênh không có ai mua vẫn hiện 0% và người mua nhiều lần không bị đếm nhiều lần.

## Checklist

- Đếm `DISTINCT user_id`, không đếm sự kiện.
- Bảng bước bằng `VALUES` để cố định thứ tự và giữ bước 0 người.
- Funnel có thứ tự: `MIN(...) FILTER` theo từng bước rồi so sánh mốc thời gian.
- Thời gian chuyển đổi: EPOCH và trung vị.
- Cửa sổ thời gian rõ ràng; dãy ngày bằng `generate_series`.
