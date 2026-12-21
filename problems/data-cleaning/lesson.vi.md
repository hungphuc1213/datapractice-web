# Làm sạch dữ liệu bằng SQL

Dữ liệu thật rất lộn xộn: cùng một khách được gõ ba kiểu, status lẫn hoa thường, giá lưu dạng chữ như `"$1,200"`, booking bị trùng, ngày tháng nhiều định dạng. Analyst tốn rất nhiều thời gian ở bước này, vì **làm sạch sai sẽ ra số sai mà trông vẫn đúng**.

Bảng ví dụ `bookings` (dữ liệu thô):

| booking_id | guest_name | nationality | status | nightly_rate | check_in |
|---|---|---|---|---|---|
| 1 | " nguyen an" | VN | Confirmed | "$120" | 2026-03-01 |
| 2 | "Nguyen An" | Vietnam | confirmed | "120.00" | 01/03/2026 |
| 3 | NULL | viet nam | CANCELLED | "" | 2026-03-05 |
| 4 | "Tran Binh" | US | confirmed | "1,050" | 2026-03-07 |
| 4 | "Tran Binh" | US | confirmed | "1,050" | 2026-03-07 |

## 1. Profile trước

Trước khi sửa, hãy đo xem dữ liệu có vấn đề gì:

```sql
SELECT COUNT(*)                              AS rows,
       COUNT(DISTINCT booking_id)            AS unique_ids,       -- 4 < 5: có trùng
       COUNT(*) - COUNT(guest_name)          AS missing_names,
       COUNT(*) FILTER (WHERE TRIM(nightly_rate) = '') AS blank_rates,
       COUNT(DISTINCT status)                AS status_variants  -- 3 cách viết
FROM bookings;
```

Một câu `SELECT status, COUNT(*) FROM bookings GROUP BY status` cho bạn thấy mọi cách viết cần xử lý.

## 2. Chuỗi: trim, hoa thường, khoảng trắng

```sql
SELECT INITCAP(TRIM(REGEXP_REPLACE(guest_name, '\s+', ' ', 'g'))) AS guest_name,
       LOWER(TRIM(status)) AS status
FROM bookings;
```

- `REGEXP_REPLACE(…, '\s+', ' ', 'g')` gộp mọi chuỗi khoảng trắng (kể cả tab, xuống dòng) thành một dấu cách; sau đó `TRIM` bỏ dấu cách đầu/cuối. Riêng `TRIM` chỉ bỏ dấu cách, không bỏ tab, nên đặt sau cùng.
- Chuẩn hóa hoa thường **trước** khi so sánh hay gom nhóm: `LOWER(TRIM(x))`.
- Chuỗi rỗng không phải NULL: `NULLIF(TRIM(x), '')` biến ô trống thành NULL để `COUNT` và `COALESCE` coi là thiếu.

## 3. Gom các biến thể về một giá trị

![Gom các biến thể chính tả về một giá trị](/lessons/data-cleaning/map-variants.svg)

```sql
SELECT CASE
         WHEN LOWER(TRIM(nationality)) IN ('vn', 'vietnam', 'viet nam') THEN 'VN'
         WHEN LOWER(TRIM(nationality)) IN ('us', 'usa', 'united states') THEN 'US'
         ELSE UPPER(TRIM(nationality))
       END AS nationality
FROM bookings;
```

Khi có nhiều biến thể, một bảng mapping nhỏ (hoặc danh sách `VALUES`) join theo khóa đã làm sạch sẽ dễ bảo trì hơn:

```sql
WITH map(raw, code) AS (VALUES ('vn','VN'), ('vietnam','VN'), ('viet nam','VN'), ('us','US'))
SELECT b.booking_id, COALESCE(m.code, UPPER(TRIM(b.nationality))) AS nationality
FROM bookings b
LEFT JOIN map m ON m.raw = LOWER(TRIM(b.nationality));
```

## 4. Số lưu dạng chữ

```sql
SELECT booking_id,
       NULLIF(REGEXP_REPLACE(nightly_rate, '[^0-9.]', '', 'g'), '')::numeric AS nightly_rate
FROM bookings;
```

`'$120'` → `120`, `'1,050'` → `1050`, `''` → NULL. Bỏ mọi ký tự không phải chữ số hay dấu chấm, biến kết quả rỗng thành NULL, rồi ép kiểu. Xem đề quy định dấu thập phân thế nào: ở một số file `1.050` nghĩa là một nghìn không trăm năm mươi.

## 5. Giá trị thiếu

- `COALESCE(guest_name, 'Unknown')`: thay NULL bằng hằng số.
- Lấy từ dòng khác của cùng đối tượng, ví dụ tên xuất hiện nhiều nhất của cùng guest_id:

```sql
SELECT b.booking_id,
       COALESCE(b.guest_name, g.best_name) AS guest_name
FROM bookings b
LEFT JOIN (
  SELECT guest_id, MODE() WITHIN GROUP (ORDER BY guest_name) AS best_name
  FROM bookings WHERE guest_name IS NOT NULL GROUP BY guest_id
) g USING (guest_id);
```

Quyết định có chủ đích: bỏ dòng, điền mặc định, hay điền từ dữ liệu liên quan. Đề bài sẽ nói cách nào.

## 6. Dữ liệu trùng

**Trùng hoàn toàn** (mọi cột giống nhau):

```sql
SELECT DISTINCT * FROM bookings;                      -- loại bỏ
SELECT booking_id, COUNT(*) FROM bookings
GROUP BY booking_id, guest_name, nationality, status, nightly_rate, check_in
HAVING COUNT(*) > 1;                                  -- liệt kê
```

**Giữ một dòng mỗi khóa** (mới nhất, đầu tiên, tốt nhất): `ROW_NUMBER` là công cụ chuẩn.

```sql
WITH ranked AS (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY guest_id ORDER BY check_in, booking_id) AS rn
  FROM bookings
)
SELECT * FROM ranked WHERE rn = 1;   -- booking đầu tiên của mỗi khách
```

Luôn thêm cột phụ để phân định (ở đây là booking_id) để kết quả xác định.

## 7. Ngày tháng nhiều định dạng

```sql
SELECT booking_id,
       CASE
         WHEN check_in ~ '^\d{4}-\d{2}-\d{2}$' THEN TO_DATE(check_in, 'YYYY-MM-DD')
         WHEN check_in ~ '^\d{2}/\d{2}/\d{4}$' THEN TO_DATE(check_in, 'DD/MM/YYYY')
       END AS check_in_date
FROM bookings;
```

`~` là phép khớp biểu thức chính quy trong PostgreSQL. Kiểm tra mẫu trước khi chuyển đổi, nếu không một giá trị lỗi sẽ làm hỏng cả phép ép kiểu. `01/03` là 1 tháng 3 hay 3 tháng 1? Đề phải nói rõ; đừng bao giờ đoán.

## 8. Xây pipeline bằng CTE

![Pipeline làm sạch xây bằng CTE](/lessons/data-cleaning/cleaning-pipeline.svg)

```sql
WITH cleaned AS (
  SELECT DISTINCT
         booking_id,
         INITCAP(TRIM(guest_name)) AS guest_name,
         LOWER(TRIM(status))       AS status,
         NULLIF(REGEXP_REPLACE(nightly_rate, '[^0-9.]', '', 'g'), '')::numeric AS nightly_rate
  FROM bookings
)
SELECT status, COUNT(*) AS bookings, ROUND(AVG(nightly_rate), 2) AS avg_rate
FROM cleaned
GROUP BY status;
```

Mỗi bước làm sạch một CTE giúp kiểm tra được từng phép biến đổi.

## Checklist

- Đã profile cột (`GROUP BY col`) để thấy mọi biến thể?
- TRIM + LOWER trước khi so sánh; ô trống đã thành NULL bằng NULLIF?
- Số dạng chữ đã bỏ ký tự thừa và ép kiểu; dấu phân cách đúng đề?
- Trùng: trùng hoàn toàn (DISTINCT) hay theo khóa (ROW_NUMBER có tiêu chí phụ)?
- Ngày nhiều định dạng được chuyển theo mẫu, không đoán?
