# Xử lý ngày giờ

Gần như báo cáo nào cũng có trục thời gian: doanh thu theo tháng, đơn theo giờ, khách mới theo tuần. Bài này đi qua các hàm ngày giờ của PostgreSQL mà Data Analyst dùng hằng ngày, và những cái bẫy hay gặp.

Bảng ví dụ `orders`:

| order_id | ordered_at | delivered_at | amount |
|---|---|---|---|
| 1 | 2025-12-31 21:40:00 | 2025-12-31 22:55:30 | 120000 |
| 2 | 2026-01-01 08:05:00 | NULL | 45000 |
| 3 | 2026-01-14 23:59:30 | 2026-01-15 00:30:00 | 80000 |

## 1. DATE, TIMESTAMP và INTERVAL

- `DATE`: chỉ có ngày (`2026-01-14`).
- `TIMESTAMP`: ngày + giờ (`2026-01-14 23:59:30`).
- `INTERVAL`: một khoảng thời gian (`1 day 02:15:00`).

```sql
SELECT ordered_at::date              AS order_day,   -- bỏ phần giờ
       ordered_at + INTERVAL '2 hours' AS plus_2h,
       DATE '2026-01-31' - DATE '2026-01-01' AS days  -- 30 (INTEGER)
FROM orders;
```

`DATE - DATE` trả về **số ngày** (số nguyên). `TIMESTAMP - TIMESTAMP` trả về **INTERVAL**.

## 2. DATE_TRUNC: gom về đầu kỳ

```sql
SELECT DATE_TRUNC('month', ordered_at)::date AS month_start,
       SUM(amount) AS revenue
FROM orders
GROUP BY 1
ORDER BY 1;
```

`DATE_TRUNC('month', …)` giữ năm và tháng, đưa phần còn lại về đầu tháng. Các mức thường dùng: `'day'`, `'week'` (Thứ Hai), `'month'`, `'quarter'`, `'year'`. Kết quả là TIMESTAMP, nên ép `::date` cho gọn.

Đừng gom theo `EXTRACT(MONTH …)` khi dữ liệu trải qua nhiều năm: tháng 1/2025 và tháng 1/2026 sẽ bị gộp làm một.

## 3. EXTRACT: lấy một phần của ngày giờ

| Biểu thức | Kết quả với `2026-01-14 23:59:30` |
|---|---|
| `EXTRACT(YEAR FROM ts)` | 2026 |
| `EXTRACT(MONTH FROM ts)` | 1 |
| `EXTRACT(QUARTER FROM ts)` | 1 |
| `EXTRACT(HOUR FROM ts)` | 23 |
| `EXTRACT(DOW FROM ts)` | 3 (Chủ Nhật = 0) |
| `EXTRACT(ISODOW FROM ts)` | 3 (Thứ Hai = 1 … Chủ Nhật = 7) |

`EXTRACT` trả về kiểu numeric: ép `::int` khi cần số nguyên. Với thứ trong tuần, đề thường dùng chuẩn ISO nên chọn `ISODOW`.

## 4. Khoảng thời gian nửa mở

Muốn lấy đơn trong 7 ngày 2026-01-08 … 2026-01-14 từ cột TIMESTAMP:

```sql
-- Sai: '2026-01-14' nghĩa là 2026-01-14 00:00:00, mất cả ngày 14
WHERE ordered_at BETWEEN '2026-01-08' AND '2026-01-14'

-- Đúng: >= ngày đầu, < ngày ngay sau ngày cuối
WHERE ordered_at >= DATE '2026-01-08'
  AND ordered_at <  DATE '2026-01-15'
```

Khoảng **nửa mở** `[đầu, cuối + 1)` đúng với mọi phần giờ, kể cả 23:59:59.999.

## 5. Thời lượng: EPOCH và AGE

```sql
SELECT order_id,
       EXTRACT(EPOCH FROM delivered_at - ordered_at) / 60 AS minutes
FROM orders
WHERE delivered_at IS NOT NULL;
```

Đơn 1 giao trong 75.5 phút. `EXTRACT(MINUTE FROM interval)` chỉ đọc phần phút (15) và bỏ mất 1 giờ, nên muốn đổi cả khoảng ra phút hay giờ thì dùng `EPOCH` (tổng số giây).

`AGE(sau, trước)` trả về khoảng theo năm, tháng, ngày, tính đúng lịch:

```sql
SELECT EXTRACT(YEAR FROM AGE(DATE '2026-01-01', DATE '2000-12-31'));  -- 25
```

Tính tuổi bằng `2026 - năm sinh` sẽ sai với người chưa tới sinh nhật trong năm.

## 6. TO_CHAR: định dạng để hiển thị

| Mẫu | Kết quả |
|---|---|
| `TO_CHAR(ts, 'YYYY-MM')` | `2026-01` |
| `TO_CHAR(ts, 'YYYY-"Q"Q')` | `2026-Q1` |
| `TO_CHAR(ts, 'FMDay')` | `Wednesday` |
| `TO_CHAR(ts, 'DD/MM/YYYY HH24:MI')` | `14/01/2026 23:59` |

- Chữ trong ngoặc kép (`"Q"`) được in nguyên văn; chữ `Q` đứng riêng là số quý.
- `Day` đệm khoảng trắng cho đủ 9 ký tự; tiền tố `FM` bỏ khoảng trắng đó.
- TO_CHAR trả về chuỗi: hãy **sắp xếp theo ngày**, không theo nhãn chữ.

## 7. Ngày tham chiếu cố định

Bài tập dùng một ngày cố định (ví dụ `DATE '2026-03-15'`) thay cho `CURRENT_DATE`, để kết quả không đổi theo ngày bạn nộp. Trong công việc thật, `CURRENT_DATE` và `NOW()` cho ngày giờ hiện tại.

## Checklist

- Gom theo `DATE_TRUNC`, không theo `EXTRACT(MONTH)` khi có nhiều năm.
- Lọc TIMESTAMP bằng khoảng nửa mở `>=` … `<`.
- Đổi INTERVAL ra phút/giờ bằng `EXTRACT(EPOCH …)`.
- Tính tuổi, số tháng bằng `AGE`.
- Sắp xếp theo giá trị ngày, hiển thị bằng `TO_CHAR`.
