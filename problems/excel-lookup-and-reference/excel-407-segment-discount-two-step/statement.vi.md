# Chiết khấu theo phân khúc (tra cứu hai bước)

> Chủ đề: **Tra cứu & tham chiếu** · Độ khó: **khó** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **DeskHub**, một cửa hàng online bán đồ văn phòng (hư cấu). Đơn hàng chỉ lưu mã; tên, giá và biểu phí nằm ở các sheet khác, nên phần lớn báo cáo bắt đầu bằng một phép tra cứu. Khách Business và Education có chiết khấu hợp đồng theo phân khúc. Đơn khách vãng lai dùng mã không có trong `customers`.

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

**Sheet `customers`** — 12 khách hàng ở dòng 2-13

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `customer_id` | số (nguyên) | Mã khách hàng (danh sách **không** được sắp xếp) |
| B | `customer_name` | văn bản | Họ tên |
| C | `city` | văn bản | Thành phố |
| D | `segment` | văn bản | Consumer, Business hoặc Education |

**Sheet `segment_rates`** — 3 phân khúc ở dòng 2-4

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `segment` | văn bản | Phân khúc khách hàng |
| B | `discount_pct` | số | Chiết khấu hợp đồng của phân khúc |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:B21** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi đơn một dòng đáp án, theo thứ tự của sheet `orders` (dòng 2 của Answer = dòng 2 của `orders`); `order_id` là tham chiếu tới `orders!A2`, `orders!A3`…

## Yêu cầu

- Hai bước: customer_id -> `segment` (customers), rồi segment -> `discount_pct` (segment_rates). Lồng XLOOKUP thứ nhất vào trong XLOOKUP thứ hai.
- Khách không có trong danh sách được **0**: bọc tất cả trong `IFNA(…, 0)`.
- Bước thứ nhất trả về `customers!D` (phân khúc).

## Kết quả

Bảng đáp án (vùng A1:B21), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | `order_id` ở cùng dòng của `orders` |
| 2 | `discount_pct` | Chiết khấu hợp đồng theo phân khúc của khách; 0 với khách không có trong danh sách |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (20/20 dòng)

| order_id | discount_pct |
|---|---|
| 70143 | 0.07 |
| 70144 | 0.07 |
| 70145 | 0 |
| 70146 | 0.07 |
| 70147 | 0.15 |
| 70148 | 0.07 |
| 70149 | 0 |
| 70150 | 0.15 |
| 70151 | 0 |
| 70152 | 0.15 |
| 70153 | 0 |
| 70154 | 0 |
| 70155 | 0.07 |
| 70156 | 0.15 |
| 70157 | 0 |
| 70158 | 0.07 |
| 70159 | 0.07 |
| 70160 | 0.15 |
| 70161 | 0.15 |
| 70162 | 0 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `XLOOKUP`, `IFNA` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
