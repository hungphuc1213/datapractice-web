# Báo cáo danh mục cho team merchandising

> Chủ đề: **SQL cơ bản: SELECT & lọc dữ liệu** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PawPantry**, một cửa hàng đồ thú cưng trực tuyến. Bảng `products` là danh mục sản phẩm do nhóm merchandising quản lý. Nhóm merchandising xem các sản phẩm mới theo từng thành phố. Họ muốn một bảng gọn, không có ô trống ở chỗ cần có giá trị, sắp xếp sao cho sản phẩm được đánh giá cao nhất của mỗi thành phố lên đầu.

## Dữ liệu

**`products`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `product_id` | INTEGER | Mã sản phẩm (khóa chính, duy nhất) |
| `product_name` | TEXT | Tên sản phẩm như trên cửa hàng (chữ hoa thường khác nhau, ví dụ `Cat ...`, `CAT ...`, `cat ...`) |
| `brand` | TEXT | Tên thương hiệu (không bao giờ NULL) |
| `pet_type` | TEXT | Thú cưng mục tiêu: `'Dog'`, `'Cat'`, `'Bird'`, `'Fish'` hoặc `'Small Pet'` (không bao giờ NULL) |
| `category` | TEXT | Nhóm sản phẩm, ví dụ `'Food'`, `'Toys'`, `'Habitat'` (không bao giờ NULL) |
| `price` | NUMERIC(8,2) | Giá bán (USD) |
| `weight_g` | INTEGER | Khối lượng vận chuyển (gram) |
| `rating` | NUMERIC(2,1) | Điểm đánh giá trung bình của khách từ 1.0 đến 5.0, NULL khi sản phẩm chưa có đánh giá |
| `stock_qty` | INTEGER | Số lượng trong kho, NULL khi thiếu lần kiểm kho gần nhất (0 nghĩa là hết hàng) |
| `launch_year` | INTEGER | Năm sản phẩm được đưa vào danh mục |
| `origin_city` | TEXT | Thành phố sản xuất, có thể NULL (không rõ) |
| `discount_code` | TEXT | Mã giảm giá đang áp dụng, ví dụ `'CLEAR90'`, `'STAFF50'`, `'SPRING10'`, hoặc NULL (không giảm giá) |

## Yêu cầu

- Chỉ sản phẩm có `launch_year >= 2020`.
- `origin_label`: giá trị `origin_city`, hoặc chữ `'Unknown'` (U viết hoa) khi `origin_city` là NULL.
- `stock_on_hand`: giá trị `stock_qty`, hoặc `0` khi `stock_qty` là NULL.
- `rating` trả về đúng như đã lưu (NULL vẫn là NULL).
- Sắp xếp theo:
  1. `origin_label` A→Z (nên `'Unknown'` được xếp theo bảng chữ cái **xen giữa** các tên thành phố khác, ví dụ sau `'Tampere'` và trước `'Valencia'`),
  2. rồi `rating` từ cao xuống thấp, sản phẩm có `rating` là NULL nằm **cuối** thành phố của nó,
  3. rồi `product_id` tăng dần.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product_id` | Mã sản phẩm |
| 2 | `product_name` | Tên sản phẩm |
| 3 | `origin_label` | Thành phố hoặc `'Unknown'` |
| 4 | `rating` | Điểm đánh giá (có thể NULL) |
| 5 | `stock_on_hand` | Tồn kho hoặc 0 |

**Sắp xếp:** `origin_label` ASC, `rating` DESC với NULL ở cuối, `product_id` ASC. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (17/17 dòng)

| product_id | product_name | origin_label | rating | stock_on_hand |
|---|---|---|---|---|
| 16 | Dog Orthopedic Bed | Austin | 4.9 | 6 |
| 20 | Dog Cooling Mat | Austin | NULL | 12 |
| 15 | Rabbit Hay Bales | Denver | 4.6 | 55 |
| 19 | Dog Salmon Jerky | Denver | 4.6 | 0 |
| 3 | Dog Dental Chews | Denver | 4.4 | 0 |
| 21 | Dog Paw Balm | Denver | 4.4 | 30 |
| 11 | Cat Litter Starter Bundle | Lyon | 4.3 | 10 |
| 10 | Catalina Ceramic Bowl | Osaka | 4.4 | 16 |
| 4 | CAT WATER FOUNTAIN | Osaka | NULL | 22 |
| 13 | Goldfish Flakes | Osaka | NULL | 0 |
| 1 | Cat Tree Tower | Porto | 4.6 | 14 |
| 9 | Kitty Cat Scratcher | Porto | 4.6 | 35 |
| 8 | Hamster Hideaway Hut | Unknown | 4.7 | 0 |
| 17 | Puppy Training Treats | Unknown | 4.6 | 90 |
| 5 | cat grooming glove | Unknown | 4.1 | 0 |
| 18 | Betta Leaf Hammock | Vancouver | 4.0 | 25 |
| 7 | Aquarium Gravel Blend | Vancouver | 3.9 | 40 |

## Ghi chú

- Trong PostgreSQL, NULL được coi là lớn hơn mọi giá trị: nằm **cuối** khi `ASC` và **đầu** khi `DESC`, trừ khi bạn viết `NULLS FIRST` / `NULLS LAST`.
- `ORDER BY` có thể dùng alias cột đã định nghĩa trong `SELECT`.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
