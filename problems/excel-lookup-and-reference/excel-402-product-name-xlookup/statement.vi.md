# Tên sản phẩm với XLOOKUP

> Chủ đề: **Tra cứu & tham chiếu** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **DeskHub**, một cửa hàng online bán đồ văn phòng (hư cấu). Đơn hàng chỉ lưu mã; tên, giá và biểu phí nằm ở các sheet khác, nên phần lớn báo cáo bắt đầu bằng một phép tra cứu. Một số đơn cũ chứa sản phẩm đã không còn trong danh mục.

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

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:B21** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi đơn một dòng đáp án, theo thứ tự của sheet `orders` (dòng 2 của Answer = dòng 2 của `orders`); `order_id` là tham chiếu tới `orders!A2`, `orders!A3`…

## Yêu cầu

- Tra `product_code` trong `products!A` và trả về `product_name` (`products!B`).
- Mã không có trong danh mục hiện `"Discontinued"` (đối số thứ 4 của XLOOKUP).
- Cả hai vùng đều **tuyệt đối** (`$A$2:$A$11`, `$B$2:$B$11`).

## Kết quả

Bảng đáp án (vùng A1:B21), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | `order_id` ở cùng dòng của `orders` |
| 2 | `product_name` | Tên sản phẩm, hoặc "Discontinued" |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (20/20 dòng)

| order_id | product_name |
|---|---|
| 74627 | Wireless Mouse |
| 74628 | Wireless Mouse |
| 74629 | Ergonomic Chair |
| 74630 | HD Webcam |
| 74631 | Ergonomic Chair |
| 74632 | Bluetooth Speaker |
| 74633 | HD Webcam |
| 74634 | Laptop Stand |
| 74635 | Portable SSD |
| 74636 | Noise Cancelling Headphones |
| 74637 | Wireless Mouse |
| 74638 | Laptop Stand |
| 74639 | HD Webcam |
| 74640 | Monitor Arm |
| 74641 | Wireless Mouse |
| 74642 | Monitor Arm |
| 74643 | Laptop Stand |
| 74644 | Laptop Stand |
| 74645 | Ergonomic Chair |
| 74646 | Monitor Arm |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `XLOOKUP` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
