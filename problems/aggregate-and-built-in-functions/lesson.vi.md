# Tổng hợp dữ liệu & hàm có sẵn

Dữ liệu thô hiếm khi trả lời trực tiếp câu hỏi kinh doanh; chính các số liệu tổng hợp mới làm được điều đó. Bài học này gồm: hàm tổng hợp (aggregate), `GROUP BY` / `HAVING`, logic điều kiện với `CASE`, và các hàm có sẵn cho chuỗi, số, ngày tháng để biến các cột dữ liệu chưa sạch thành chỉ số đáng tin cậy.

Bảng ví dụ `trips`:

| trip_id | city | tier | fare | distance_km | status | started_at |
|---|---|---|---|---|---|---|
| 1 | Hanoi | car | 120 | 8.2 | completed | 2026-03-01 08:10 |
| 2 | Hanoi | bike | 35 | 3.1 | completed | 2026-03-01 09:00 |
| 3 | HCMC | car | NULL | 12.0 | cancelled | 2026-03-02 18:30 |
| 4 | HCMC | car | 150 | 10.5 | completed | 2026-03-03 07:45 |
| 5 | HCMC | bike | 40 | 4.0 | completed | 2026-03-03 21:15 |

## 1. Hàm tổng hợp

| Hàm | Trả về | Xử lý NULL |
|---|---|---|
| `COUNT(*)` | số dòng | đếm mọi dòng |
| `COUNT(col)` | số dòng col khác NULL | bỏ qua NULL |
| `COUNT(DISTINCT col)` | số giá trị khác nhau (không NULL) | bỏ qua NULL |
| `SUM`, `AVG`, `MIN`, `MAX` | tổng, trung bình, nhỏ nhất, lớn nhất | bỏ qua NULL |

```sql
SELECT COUNT(*)          AS trips,        -- 5
       COUNT(fare)       AS paid_trips,   -- 4 (chuyến 3 có fare NULL)
       SUM(fare)         AS revenue,      -- 345
       AVG(fare)         AS avg_fare,     -- 86.25 = 345 / 4, không phải / 5!
       COUNT(DISTINCT city) AS cities     -- 2
FROM trips;
```

**Bẫy NULL:** `AVG` bỏ qua NULL. Nếu đề nói "fare thiếu tính là 0" thì viết `AVG(COALESCE(fare, 0))` (= 69).

**Bẫy chia số nguyên:** trong PostgreSQL `7 / 2 = 3`. Ép kiểu trước: `7::numeric / 2 = 3.5`, hoặc `1.0 * a / b`.

## 2. GROUP BY: mỗi nhóm một dòng

![GROUP BY gom mỗi nhóm thành một dòng](/lessons/aggregate-and-built-in-functions/group-by.svg)

```sql
SELECT city, tier,
       COUNT(*)  AS trips,
       SUM(fare) AS revenue
FROM trips
GROUP BY city, tier
ORDER BY city, tier;
```

| city | tier | trips | revenue |
|---|---|---|---|
| HCMC | bike | 1 | 40 |
| HCMC | car | 2 | 150 |
| Hanoi | bike | 1 | 35 |
| Hanoi | car | 1 | 120 |

**Quy tắc:** mỗi cột trong SELECT phải nằm trong `GROUP BY` hoặc nằm trong một hàm tổng hợp.

## 3. WHERE và HAVING

- `WHERE` lọc **dòng trước** khi gom nhóm.
- `HAVING` lọc **nhóm sau** khi tổng hợp (dùng được hàm tổng hợp).

![WHERE lọc dòng, HAVING lọc nhóm](/lessons/aggregate-and-built-in-functions/where-vs-having.svg)

```sql
SELECT city, AVG(fare) AS avg_fare
FROM trips
WHERE status = 'completed'      -- lọc dòng
GROUP BY city
HAVING COUNT(*) >= 2;           -- lọc nhóm
```

## 4. CASE: logic điều kiện

```sql
SELECT trip_id, distance_km,
       CASE
         WHEN distance_km < 5  THEN 'short'
         WHEN distance_km < 10 THEN 'medium'
         ELSE 'long'
       END AS distance_band
FROM trips;
```

- Điều kiện được xét **từ trên xuống**; nhánh đúng đầu tiên được chọn, nên hãy xếp các khoảng từ nhỏ đến lớn.
- Không có `ELSE` thì dòng không khớp nhận NULL.
- Cẩn thận với giá trị biên: 5 km là "short" hay "medium"? Hãy làm đúng theo đề (`<` hay `<=`).

### Tổng hợp có điều kiện (pivot)

Đặt CASE bên trong hàm tổng hợp để đếm hoặc cộng theo từng loại trên cùng một dòng:

```sql
SELECT city,
       COUNT(*) FILTER (WHERE status = 'completed') AS completed,
       SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled,
       ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'cancelled') / COUNT(*), 1) AS cancel_rate_pct
FROM trips
GROUP BY city;
```

`FILTER (WHERE …)` là cách viết gọn của PostgreSQL; `SUM(CASE …)` chạy được ở mọi database.

## 5. Hàm chuỗi

| Hàm | Ví dụ | Kết quả |
|---|---|---|
| `TRIM(s)` | `TRIM('  Hanoi ')` | `'Hanoi'` |
| `LOWER` / `UPPER` | `LOWER('HaNoi')` | `'hanoi'` |
| `INITCAP` | `INITCAP('nguyen van a')` | `'Nguyen Van A'` |
| `LENGTH` | `LENGTH('abc')` | 3 |
| `REPLACE` | `REPLACE('0901-234', '-', '')` | `'0901234'` |
| `SUBSTRING` / `LEFT` / `RIGHT` | `LEFT('VN-123', 2)` | `'VN'` |
| `SPLIT_PART` | `SPLIT_PART('a@b.com', '@', 2)` | `'b.com'` |
| `CONCAT` / `\|\|` | `first \|\| ' ' \|\| last` | chuỗi ghép |
| `REGEXP_REPLACE` | `REGEXP_REPLACE(s, '\s+', ' ', 'g')` | gộp khoảng trắng |

Làm sạch trước khi so sánh hay gom nhóm: `GROUP BY LOWER(TRIM(city))` để `'Hanoi '` và `'hanoi'` vào cùng một nhóm.

Tách chuỗi thành từng từ: `UNNEST(STRING_TO_ARRAY(LOWER(feedback), ' '))` trả về mỗi từ một dòng, sau đó `GROUP BY` và đếm.

## 6. Hàm số

`ROUND(x, 2)`, `CEIL`, `FLOOR`, `ABS`, `GREATEST(a, b)`, `LEAST(a, b)`. Bảo vệ phép chia bằng `NULLIF`:

```sql
SELECT city, SUM(fare) / NULLIF(SUM(distance_km), 0) AS fare_per_km
FROM trips GROUP BY city;   -- ra NULL thay vì lỗi chia cho 0
```

## 7. Hàm ngày tháng (PostgreSQL)

| Hàm | Ví dụ | Kết quả |
|---|---|---|
| `DATE_TRUNC('month', ts)` | 2026-03-17 10:00 | 2026-03-01 00:00 |
| `EXTRACT(HOUR FROM ts)` | 08:10 | 8 |
| `EXTRACT(DOW FROM ts)` | Chủ nhật | 0 (Chủ nhật) … 6 (Thứ Bảy) |
| `ts::date` | 2026-03-01 08:10 | 2026-03-01 |
| `TO_CHAR(ts, 'YYYY-MM')` | | `'2026-03'` |
| `ts + INTERVAL '7 days'` | | một tuần sau |
| `AGE(a, b)` / `a - b` | | khoảng thời gian giữa hai mốc |

```sql
SELECT DATE_TRUNC('day', started_at)::date AS trip_day, COUNT(*) AS trips
FROM trips
WHERE started_at < '2026-03-03'          -- mốc cắt: mọi chuyến trước 3/3
GROUP BY 1
ORDER BY 1;
```

`GROUP BY 1` nghĩa là "gom theo cột thứ nhất trong SELECT".

## Checklist trước khi nộp bài

- `COUNT(*)` hay `COUNT(col)`? NULL có được đếm không?
- Đã tránh chia số nguyên (ép sang numeric)?
- Các nhánh CASE đúng thứ tự, ranh giới `<` / `<=` đúng đề?
- Đã làm sạch chuỗi (TRIM/LOWER) trước khi gom nhóm hay so sánh?
- Phép chia có `NULLIF(…, 0)`, làm tròn đúng yêu cầu?
