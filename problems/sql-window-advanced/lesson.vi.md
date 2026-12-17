# Window function nâng cao

Bạn đã biết PARTITION BY, ROW_NUMBER, RANK, LAG và lũy kế. Bài này đi sâu vào frame, các hàm phân vị và ba mẫu bài toán hay gặp trong công việc: gaps & islands, chia phiên (sessionization) và lấy bản ghi mới nhất.

## 1. Frame: ROWS và RANGE

Frame quyết định những dòng nào quanh dòng hiện tại được đưa vào phép tính.

```sql
SUM(boxes) OVER (PARTITION BY kitchen ORDER BY day
                 ROWS BETWEEN 6 PRECEDING AND CURRENT ROW)            -- 7 dòng gần nhất
SUM(boxes) OVER (PARTITION BY kitchen ORDER BY day
                 RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW)  -- 7 ngày lịch
```

| day | boxes | ROWS 6 PRECEDING | RANGE 6 days |
|---|---|---|---|
| 03-01 | 10 | 10 | 10 |
| 03-02 | 20 | 30 | 30 |
| 03-07 | 5 | 35 | 35 |
| 03-09 | 8 | 43 | 13 |

Ngày 03-09: cửa sổ 7 ngày lịch là 03-03 … 03-09, chỉ có 03-07 và 03-09. `ROWS` thì vẫn lấy cả 03-01, 03-02. Khi dữ liệu có ngày trống, "7 ngày gần nhất" phải dùng `RANGE` với INTERVAL (hoặc tạo đủ dãy ngày trước).

**Frame mặc định**: có `ORDER BY` mà không ghi frame thì là `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`. Các dòng bằng nhau ở cột ORDER BY là **peer** và nhận cùng một giá trị lũy kế. Muốn cộng dồn từng dòng một: ghi rõ `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` và thêm cột phụ để thứ tự là duy nhất.

## 2. Phân vị: PERCENT_RANK, CUME_DIST, NTILE

Với orders = 40, 55, 55, 90 (tăng dần):

| orders | RANK | PERCENT_RANK | CUME_DIST |
|---|---|---|---|
| 40 | 1 | 0.000 | 0.25 |
| 55 | 2 | 0.333 | 0.75 |
| 55 | 2 | 0.333 | 0.75 |
| 90 | 4 | 1.000 | 1.00 |

- `PERCENT_RANK() = (rank − 1) / (số dòng − 1)`: từ 0 đến 1.
- `CUME_DIST()` = tỉ lệ dòng có giá trị ≤ dòng hiện tại.
- `NTILE(4)` chia thành 4 nhóm **số lượng bằng nhau**; khác với chia khoảng giá trị đều nhau.

Hai hàm đầu trả về double precision: `ROUND(x::numeric, 3)`.

## 3. Trung vị và phân vị: PERCENTILE_CONT

```sql
SELECT city,
       PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY minutes) AS median_minutes,
       PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY minutes) AS p90_minutes
FROM deliveries
GROUP BY city;
```

Đây là **hàm tổng hợp có thứ tự** (ordered-set aggregate), dùng với GROUP BY như SUM. `PERCENTILE_CONT` nội suy (số lượng chẵn → trung bình hai giá trị giữa); `PERCENTILE_DISC` trả về một giá trị có thật. Trung vị chịu được outlier tốt hơn trung bình.

## 4. Gaps & islands: chuỗi ngày liên tiếp

Trong một chuỗi ngày liên tiếp, `ngày − ROW_NUMBER()` không đổi:

| login_day | rn | login_day − rn |
|---|---|---|
| 03-01 | 1 | 02-28 |
| 03-02 | 2 | 02-28 |
| 03-03 | 3 | 02-28 |
| 03-06 | 4 | 03-02 |
| 03-07 | 5 | 03-02 |

```sql
WITH g AS (
    SELECT player_id, login_day,
           login_day - (ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY login_day))::int AS grp
    FROM logins
)
SELECT player_id, MIN(login_day) AS run_start, COUNT(*) AS run_days
FROM g
GROUP BY player_id, grp;
```

Mỗi giá trị `grp` là một "hòn đảo" (chuỗi liên tiếp). Mẹo này cần mỗi người mỗi ngày đúng một dòng; nếu có trùng, `SELECT DISTINCT` trước.

## 5. Sessionization: tách phiên bằng LAG

Một phiên mới bắt đầu khi khoảng cách với sự kiện trước lớn hơn ngưỡng:

```sql
WITH f AS (
    SELECT player_id, opened_at,
           CASE WHEN opened_at - LAG(opened_at) OVER (PARTITION BY player_id ORDER BY opened_at)
                     <= INTERVAL '30 minutes'
                THEN 0 ELSE 1 END AS new_session
    FROM app_opens
)
SELECT player_id, opened_at,
       SUM(new_session) OVER (PARTITION BY player_id ORDER BY opened_at) AS session_no
FROM f;
```

Dòng đầu tiên có LAG = NULL; điều kiện NULL không đúng nên rơi vào ELSE và được tính là phiên mới. Lũy kế các cờ cho số thứ tự phiên.

## 6. Lấy bản ghi mới nhất của mỗi nhóm

```sql
WITH r AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id
                                 ORDER BY updated_at DESC, change_id DESC) AS rn
    FROM address_changes
)
SELECT * FROM r WHERE rn = 1;
```

- `ROW_NUMBER` bảo đảm đúng một dòng; `RANK` sẽ giữ mọi dòng đồng hạng.
- JOIN với `MAX(updated_at)` trả về hai dòng khi hai bản ghi cùng thời điểm.
- Luôn thêm cột phụ (ở đây `change_id`) để thứ tự là duy nhất.

## Checklist

- "N ngày gần nhất" với dữ liệu có ngày trống: `RANGE` + INTERVAL.
- Lũy kế từng dòng: ghi rõ `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`.
- Trung vị bằng `PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY …)`.
- Gaps & islands: `ngày − ROW_NUMBER()`.
- Bản ghi mới nhất: `ROW_NUMBER() … = 1` với cột phụ phá hòa.
