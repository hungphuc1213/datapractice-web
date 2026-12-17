# Kết hợp bảng: JOIN & UNION

Dữ liệu kinh doanh nằm rải rác ở nhiều bảng: rider một bảng, chuyến đi một bảng, trạm một bảng. **JOIN** đặt các cột cạnh nhau bằng cách khớp khóa; **UNION** xếp các dòng chồng lên nhau. Chọn sai loại join là nguyên nhân phổ biến nhất khiến query cho ra con số "gần đúng" mà khó phát hiện.

Bảng ví dụ:

`riders`

| rider_id | name | invited_by |
|---|---|---|
| 1 | An | NULL |
| 2 | Binh | 1 |
| 3 | Chi | 1 |
| 4 | Dung | 2 |

`rides`

| ride_id | rider_id | station_id | fare | status |
|---|---|---|---|---|
| 10 | 1 | S1 | 30 | completed |
| 11 | 1 | S2 | 25 | completed |
| 12 | 2 | S1 | 40 | cancelled |
| 13 | 9 | S2 | 20 | completed |

(rider 9 không có trong `riders`; Chi và Dung chưa đi chuyến nào.)

## 1. INNER JOIN: chỉ giữ dòng khớp

![Các dòng được giữ bởi INNER JOIN, LEFT JOIN và anti-join](/lessons/joins-and-unions/join-types.svg)

```sql
SELECT r.name, d.ride_id, d.fare
FROM riders AS r
JOIN rides  AS d ON d.rider_id = r.rider_id;
```

Kết quả gồm chuyến 10, 11, 12. Chi và Dung (chưa có chuyến) cùng chuyến 13 (rider không tồn tại) bị loại khỏi kết quả.

## 2. LEFT JOIN: giữ mọi dòng của bảng bên trái

```sql
SELECT r.name, COUNT(d.ride_id) AS rides, COALESCE(SUM(d.fare), 0) AS spend
FROM riders AS r
LEFT JOIN rides AS d ON d.rider_id = r.rider_id
GROUP BY r.name;
```

| name | rides | spend |
|---|---|---|
| An | 2 | 55 |
| Binh | 1 | 40 |
| Chi | 0 | 0 |
| Dung | 0 | 0 |

- Đếm `COUNT(d.ride_id)`, không phải `COUNT(*)`: rider không khớp vẫn tạo ra một dòng toàn NULL, và `COUNT(*)` sẽ đếm dòng đó là 1.
- `COALESCE(SUM(...), 0)` biến "không có chuyến" thành 0 khi đề yêu cầu hiển thị số 0.

### Bẫy WHERE

```sql
-- Sai: WHERE trên bảng bên phải lại loại Chi và Dung (status của họ là NULL)
FROM riders r LEFT JOIN rides d ON d.rider_id = r.rider_id
WHERE d.status = 'completed'

-- Đúng: đưa điều kiện của bảng bên phải vào ON
FROM riders r LEFT JOIN rides d ON d.rider_id = r.rider_id AND d.status = 'completed'
```

## 3. Anti-join: dòng KHÔNG có cặp

"Rider chưa từng hoàn thành chuyến nào":

```sql
SELECT r.rider_id, r.name
FROM riders r
LEFT JOIN rides d ON d.rider_id = r.rider_id AND d.status = 'completed'
WHERE d.ride_id IS NULL;            -- Binh, Chi, Dung

-- Cùng kết quả, thường dễ đọc hơn:
SELECT r.rider_id, r.name
FROM riders r
WHERE NOT EXISTS (
  SELECT 1 FROM rides d WHERE d.rider_id = r.rider_id AND d.status = 'completed'
);
```

Tránh `NOT IN (SELECT rider_id …)` khi cột đó có thể NULL: chỉ một NULL là cả kết quả rỗng.

## 4. RIGHT và FULL OUTER JOIN

- `RIGHT JOIN` = LEFT JOIN với hai bảng đổi chỗ (trong thực tế, người ta thường đổi thứ tự bảng rồi dùng LEFT JOIN).
- `FULL OUTER JOIN` giữ dòng không khớp ở **cả hai** phía. Hữu ích khi đối chiếu hai danh sách, ví dụ ngân sách và chi tiêu thực tế:

```sql
SELECT COALESCE(b.station_id, s.station_id) AS station_id,
       COALESCE(b.budget, 0) AS budget,
       COALESCE(s.spend, 0)  AS spend
FROM budget b
FULL OUTER JOIN spend s ON s.station_id = b.station_id;
```

## 5. Fan-out: tổng hợp trước rồi mới join

Nếu một trạm có 3 dòng ngân sách và 5 dòng chi tiêu, join trực tiếp sẽ ra 3 × 5 = 15 dòng và mọi SUM bị phóng đại. Hãy tổng hợp mỗi bên về một dòng mỗi khóa trước:

![Fan-out nhân bản dòng sau join một-nhiều](/lessons/joins-and-unions/fan-out.svg)

```sql
WITH b AS (SELECT station_id, SUM(amount) AS budget FROM budget_lines GROUP BY station_id),
     s AS (SELECT station_id, SUM(amount) AS spend  FROM spend_lines  GROUP BY station_id)
SELECT b.station_id, b.budget, COALESCE(s.spend, 0) AS spend
FROM b LEFT JOIN s USING (station_id);
```

Mẹo kiểm tra: `COUNT(*)` trước và sau khi join. Nếu số dòng tăng bất thường, bạn đang bị fan-out.

## 6. SELF JOIN: bảng tự nối với chính nó

"Ai mời ai" dùng `riders` hai lần với hai alias khác nhau:

```sql
SELECT r.name AS rider, i.name AS invited_by
FROM riders r
LEFT JOIN riders i ON i.rider_id = r.invited_by;
```

| rider | invited_by |
|---|---|
| An | NULL |
| Binh | An |
| Chi | An |
| Dung | Binh |

Với chuỗi mời nhiều tầng (An → Binh → Dung) bạn cần CTE đệ quy (`WITH RECURSIVE`), được trình bày ở chủ đề sau.

## 7. CROSS JOIN: mọi tổ hợp

CROSS JOIN tạo lưới đầy đủ, ví dụ mọi loại trạm × mọi tuần, để tuần không có chuyến nào vẫn hiện số 0:

```sql
WITH weeks AS (SELECT generate_series(DATE '2026-03-02', DATE '2026-03-23', INTERVAL '7 days')::date AS week)
SELECT t.station_type, w.week, COUNT(d.ride_id) AS rides
FROM (SELECT DISTINCT station_type FROM stations) t
CROSS JOIN weeks w
LEFT JOIN stations s ON s.station_type = t.station_type
LEFT JOIN rides d ON d.station_id = s.station_id AND DATE_TRUNC('week', d.started_at)::date = w.week
GROUP BY t.station_type, w.week;
```

Công thức: **lưới (CROSS JOIN) → LEFT JOIN dữ liệu thực → COUNT/COALESCE**.

## 8. UNION và UNION ALL

Xếp chồng kết quả có **cùng số cột và kiểu tương thích**:

```sql
SELECT rider_id, 'app'   AS channel, fare FROM app_rentals
UNION ALL
SELECT rider_id, 'kiosk' AS channel, fare FROM kiosk_rentals;
```

- `UNION ALL` giữ mọi dòng (nhanh hơn, và đúng là điều bạn cần khi tính tổng).
- `UNION` bỏ các dòng trùng. Hai lượt thuê giống hệt nhau giá 20k sẽ chỉ còn một: một lỗi âm thầm làm sai tổng.
- Tên cột lấy theo SELECT đầu tiên; `ORDER BY` đặt ở cuối cùng.

## Checklist trước khi nộp bài

- Dòng nào phải giữ lại? Chỉ dòng khớp → INNER; toàn bộ bảng A → LEFT từ A.
- Với LEFT JOIN, điều kiện của bảng phải đặt trong `ON`; đếm theo cột của bảng phải.
- Cần "không có cặp"? LEFT JOIN … IS NULL hoặc NOT EXISTS.
- Số dòng tăng vọt? Tổng hợp trước khi join.
- Xếp chồng dòng? Dùng UNION ALL, trừ khi thật sự cần bỏ trùng.
