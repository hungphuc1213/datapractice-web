# Thành tiền từng đơn (tình huống tổng hợp)

> Chủ đề: **Tra cứu & tham chiếu** · Độ khó: **khó** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **DeskHub**, một cửa hàng online bán đồ văn phòng (hư cấu). Đơn hàng chỉ lưu mã; tên, giá và biểu phí nằm ở các sheet khác, nên phần lớn báo cáo bắt đầu bằng một phép tra cứu. Tài chính cần thành tiền của từng dòng đơn: giá lấy từ danh mục, chiết khấu theo bậc số lượng.

## Dữ liệu

**Sheet `orders`** — 20 đơn ở dòng 2-21, sắp theo ngày

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `order_id` | số (nguyên) | Mã đơn |
| B | `customer_id` | số (nguyên) | Mã khách hàng (xem `customers`) |
| C | `product_code` | văn bản | Mã sản phẩm (xem `products`) |
| D | `qty` | số (nguyên) | Số lượng đặt |
| E | `zone` | văn bản | Vùng giao hàng (Zone 1-4) |
| F | `weight_band` | văn bản | Nhóm cân nặng kiện hàng: w_0_1kg, w_1_5kg hoặc w_5_20kg |
| G | `order_date` | ngày | Ngày đặt (đơn được sắp theo ngày) |

**Sheet `products`** — 10 sản phẩm ở dòng 2-11 (sản phẩm ngừng bán không còn trong danh sách)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `product_code` | văn bản | Mã sản phẩm |
| B | `product_name` | văn bản | Tên sản phẩm |
| C | `category` | văn bản | Nhóm hàng |
| D | `unit_price` | số (2 chữ số thập phân) | Giá một đơn vị (USD) |

**Sheet `qty_discounts`** — 4 bậc ở dòng 2-5

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `min_qty` | số (nguyên) | Số lượng nhỏ nhất của bậc (sắp tăng dần, dòng đầu là 1) |
| B | `discount_pct` | số | Mức giảm của bậc (0.05 = 5%) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:C21** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi đơn một dòng đáp án, theo thứ tự của sheet `orders` (dòng 2 của Answer = dòng 2 của `orders`); `order_id` là tham chiếu tới `orders!A2`, `orders!A3`…

## Yêu cầu

- `unit_price` lấy từ `products` theo `product_code`; sản phẩm ngừng bán (không tìm thấy) có giá **0** (`IFNA`).
- Tỷ lệ chiết khấu lấy từ `qty_discounts` bằng khớp **gần đúng** trên `qty`.
- `line_total` = `qty` × `unit_price` × (1 − tỷ lệ), làm tròn 2 chữ số thập phân.

## Kết quả

Bảng đáp án (vùng A1:C21), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | `order_id` ở cùng dòng của `orders` |
| 2 | `unit_price` | Giá sản phẩm; 0 nếu ngừng bán |
| 3 | `line_total` | qty × unit_price × (1 − chiết khấu theo bậc), 2 chữ số thập phân |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (20/20 dòng)

| order_id | unit_price | line_total |
|---|---|---|
| 77401 | 180.98 | 180.98 |
| 77402 | 151.98 | 607.92 |
| 77403 | 234.6 | 469.2 |
| 77404 | 26.97 | 107.88 |
| 77405 | 0 | 0 |
| 77406 | 0 | 0 |
| 77407 | 180.98 | 1375.45 |
| 77408 | 234.6 | 469.2 |
| 77409 | 243.38 | 1216.9 |
| 77410 | 111.85 | 335.55 |
| 77411 | 163.98 | 163.98 |
| 77412 | 111.85 | 223.7 |
| 77413 | 151.98 | 455.94 |
| 77414 | 111.85 | 223.7 |
| 77415 | 180.98 | 180.98 |
| 77416 | 163.98 | 327.96 |
| 77417 | 212.38 | 3249.41 |
| 77418 | 26.97 | 53.94 |
| 77419 | 243.38 | 973.52 |
| 77420 | 180.98 | 542.94 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `XLOOKUP`, `VLOOKUP` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
