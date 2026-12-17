# Mật độ vùng phục vụ theo thành phố

> Chủ đề: **Tổng hợp dữ liệu & hàm có sẵn** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại ZipRide, một công ty gọi xe (hư cấu). Mỗi thành phố được chia thành các khu vực phục vụ; bảng `city_zones` do đội vận hành tự gõ nên tên thành phố lộn xộn. Nhóm mở rộng thị trường muốn một bảng thông tin cho mỗi thành phố về các khu vực phục vụ. Cần chuẩn hóa giá trị `city` trước.

## Dữ liệu

**`city_zones`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `zone_id` | INTEGER | Mã khu vực (khóa chính) |
| `city` | TEXT | Tên thành phố do đội vận hành gõ: chữ hoa thường lẫn lộn, thừa khoảng trắng; có thể NULL hoặc rỗng |
| `zone_name` | TEXT | Tên khu vực |
| `area_km2` | NUMERIC(8,2) | Diện tích khu vực (km²), `>= 0` (0 với khu vực chưa được khảo sát diện tích) |
| `population` | INTEGER | Số dân sống trong khu vực, luôn `> 0` |
| `launch_year` | INTEGER | Năm ZipRide bắt đầu phục vụ khu vực, có thể NULL (chưa triển khai) |

## Yêu cầu

- **Chuẩn hóa** `city`: bỏ khoảng trắng đầu/cuối, gộp mọi chuỗi khoảng trắng bên trong thành một dấu cách, rồi viết hoa chữ cái đầu mỗi từ (`INITCAP`). Nếu kết quả là NULL hoặc chuỗi rỗng, dùng `'Unknown'`. Ví dụ: `'  kessel  BAY '` → `'Kessel Bay'`. Nhóm theo giá trị đã chuẩn hóa này.
- `zone_count`: số khu vực trong nhóm.
- `total_population`: tổng `population`.
- `density_per_km2`: **tổng** dân số chia cho **tổng** diện tích của nhóm (tỉ số của hai tổng, không phải trung bình mật độ từng khu vực), làm tròn **2 chữ số thập phân**. Nếu tổng diện tích bằng 0, trả về **NULL**.
- `avg_side_km`: trung bình trong nhóm của `SQRT(area_km2)` (cạnh của hình vuông có diện tích đó), làm tròn **2 chữ số thập phân**.
- `max_pop_digits`: số chữ số lớn nhất của `population` trong nhóm (ví dụ 120050 có 6 chữ số). Gợi ý: `LENGTH(population::text)` hoặc `FLOOR(LOG(population)) + 1` (`LOG` là cơ số 10).
- `launched_2025_plus`: số khu vực của nhóm có `launch_year >= 2025`. `launch_year` là NULL không được tính. Bằng 0 khi không có.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `city` | Thành phố đã chuẩn hóa |
| 2 | `zone_count` | Số khu vực |
| 3 | `total_population` | Tổng dân số |
| 4 | `density_per_km2` | Số dân trên mỗi km², 2 chữ số thập phân, NULL nếu tổng diện tích bằng 0 |
| 5 | `avg_side_km` | Trung bình SQRT(area_km2), 2 chữ số thập phân |
| 6 | `max_pop_digits` | Số chữ số lớn nhất của dân số |
| 7 | `launched_2025_plus` | Số khu vực có launch_year >= 2025 |

**Sắp xếp:** `zone_count` giảm dần, rồi `city` tăng dần.

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| city | zone_count | total_population | density_per_km2 | avg_side_km | max_pop_digits | launched_2025_plus |
|---|---|---|---|---|---|---|
| Lumora | 4 | 270850 | 5672.25 | 3.02 | 6 | 1 |
| Brightwater | 2 | 44450 | 4938.89 | 1.50 | 5 | 1 |
| Kessel Bay | 2 | 40700 | 1829.21 | 3.25 | 5 | 1 |
| Northfield | 1 | 120 | NULL | 0.00 | 3 | 1 |
| Unknown | 1 | 1500 | 666.67 | 1.50 | 4 | 0 |

## Ghi chú

- `REGEXP_REPLACE(s, '\s+', ' ', 'g')` gộp các khoảng trắng lặp lại.
- `NULLIF(total_area, 0)` tránh lỗi chia cho 0.
- `COUNT(CASE WHEN ... THEN 1 ELSE 0 END)` đếm mọi dòng - `COUNT` chỉ bỏ qua NULL.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
