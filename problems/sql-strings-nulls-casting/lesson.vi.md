# Chuỗi, NULL & ép kiểu

Dữ liệu do người dùng nhập vào hiếm khi sạch: thừa khoảng trắng, lẫn hoa thường, số lưu dạng chữ, ô bỏ trống. Bài này gom các công cụ để xử lý chuỗi, giá trị thiếu và kiểu dữ liệu ngay trong câu SQL.

Bảng ví dụ `leads`:

| lead_id | full_name | email | phone | budget |
|---|---|---|---|---|
| 1 | `  nguyen an ` | ` AN5@GMAIL.COM` | `+84 912 345 678` | `1,500,000` |
| 2 | `TRAN binh` | NULL | `0987 654 321` | `' '` |
| 3 | `Le Chi` | `chi@lydemo.edu.vn` | NULL | NULL |

## 1. NULL: giá trị không biết

- Mọi phép tính với NULL đều ra NULL: `5 + NULL`, `'a' || NULL`.
- So sánh với NULL không bao giờ đúng: dùng `IS NULL` / `IS NOT NULL`.
- Hàm tổng hợp (`SUM`, `AVG`, `COUNT(cột)`) **bỏ qua** NULL; `COUNT(*)` đếm mọi dòng.

## 2. COALESCE và NULLIF

```sql
COALESCE(email, phone, 'no contact')   -- giá trị đầu tiên khác NULL
NULLIF(TRIM(email), '')                -- chuỗi trống → NULL
```

Hai hàm này hay đi cùng nhau: `NULLIF` biến giá trị "giả" (chuỗi trống, số 0) thành NULL, rồi `COALESCE` chọn phương án dự phòng.

**Chia an toàn**: `NULLIF(mẫu, 0)` khiến phép chia cho 0 ra NULL thay vì báo lỗi.

```sql
SELECT signups * 100.0 / NULLIF(clicks, 0) AS signup_rate FROM campaigns;
```

Khi đề nói "NULL khi không có click", đừng thay bằng 0: con số 0% nghĩa là "có click nhưng không ai đăng ký", khác hẳn "không đo được".

## 3. Làm sạch chuỗi

| Hàm | Ví dụ | Kết quả |
|---|---|---|
| `TRIM(s)` | `TRIM('  nguyen an ')` | `nguyen an` |
| `LOWER(s)` / `UPPER(s)` | `LOWER(' AN5@GMAIL.COM')` | ` an5@gmail.com` |
| `INITCAP(s)` | `INITCAP('TRAN binh')` | `Tran Binh` |
| `LENGTH(s)` | `LENGTH('Le Chi')` | 6 |
| `REPLACE(s, a, b)` | `REPLACE('1,500,000', ',', '')` | `1500000` |
| `SPLIT_PART(s, sep, n)` | `SPLIT_PART('chi@lydemo.edu.vn', '@', 2)` | `lydemo.edu.vn` |
| `SUBSTRING(s FROM i FOR n)` | `SUBSTRING('0912345678' FROM 1 FOR 4)` | `0912` |

Thứ tự hay dùng: `LOWER(TRIM(cột))` trước khi so sánh hay GROUP BY, để `Gmail.com` và `gmail.com ` về chung một nhóm.

## 4. Tìm theo mẫu: LIKE và ILIKE

```sql
WHERE full_name ILIKE '%nguyen%'   -- chứa "nguyen", không phân biệt hoa thường
  AND source    ILIKE 'facebook%'  -- bắt đầu bằng "facebook"
```

`%` khớp chuỗi bất kỳ, `_` khớp đúng một ký tự. `LIKE` phân biệt hoa thường; `ILIKE` (riêng PostgreSQL) thì không.

## 5. Ghép chuỗi: ||, CONCAT, CONCAT_WS

| Cách viết | Kết quả khi city là NULL |
|---|---|
| `name \|\| ' - ' \|\| city` | NULL |
| `CONCAT(name, ' - ', city)` | `Le Chi - ` |
| `CONCAT_WS(' - ', name, city)` | `Le Chi` |

`CONCAT_WS` (with separator) chỉ đặt dấu phân cách giữa các phần khác NULL, nên là lựa chọn an toàn cho nhãn và địa chỉ.

## 6. Biểu thức chính quy: REGEXP_REPLACE

```sql
REGEXP_REPLACE('+84 912 345 678', '[^0-9]', '', 'g')   -- '84912345678'
```

`[^0-9]` = mọi ký tự không phải chữ số; cờ `'g'` thay ở mọi vị trí. Sau đó chuẩn hóa đầu số: `CASE WHEN d LIKE '84%' THEN '0' || SUBSTRING(d FROM 3) ELSE d END`. Đừng dùng `REPLACE(d, '84', '0')` vì nó thay cả "84" nằm giữa số.

## 7. Ép kiểu: CAST và ::

```sql
CAST('1500000' AS NUMERIC)     -- 1500000
'2026-03-15'::date             -- DATE
NULLIF(REPLACE(TRIM(budget), ',', ''), '')::numeric
```

Ép chuỗi trống `''` sang số sẽ **báo lỗi**, nên làm sạch và `NULLIF` trước khi ép. Ép một vế phép chia sang `numeric` để không bị chia số nguyên.

## 8. Làm tròn

| Hàm | 2.17 | -2.17 |
|---|---|---|
| `ROUND(x, 1)` | 2.2 | -2.2 |
| `CEIL(x)` | 3 | -2 |
| `FLOOR(x)` | 2 | -3 |
| `TRUNC(x)` | 2 | -2 |

Số thùng cần dùng = `CEIL(số món / sức chứa)`. Làm tròn lên nửa đơn vị: `CEIL(x * 2) / 2`.

## Checklist

- Làm sạch (`TRIM`, `LOWER`) trước khi so sánh hoặc gom nhóm.
- Chuỗi trống → NULL bằng `NULLIF` trước khi ép kiểu hay COALESCE.
- Chia bằng `NULLIF(mẫu, 0)` và `100.0`.
- Ghép nhãn có thể thiếu phần bằng `CONCAT_WS`.
- Chọn đúng hàm làm tròn: ROUND, CEIL hay FLOOR.
