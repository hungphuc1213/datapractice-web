# Đơn gần nhất của mỗi khách hàng

> Chủ đề: **Tra cứu & tham chiếu** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **DeskHub**, một cửa hàng online bán đồ văn phòng (hư cấu). Đơn hàng chỉ lưu mã; tên, giá và biểu phí nằm ở các sheet khác, nên phần lớn báo cáo bắt đầu bằng một phép tra cứu. Quản lý khách hàng muốn biết đơn gần nhất của từng khách. Các đơn được sắp theo ngày.

## Dữ liệu

**Sheet `customers`** — 12 khách hàng ở dòng 2-13

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `customer_id` | số (nguyên) | Mã khách hàng (danh sách **không** được sắp xếp) |
| B | `customer_name` | văn bản | Họ tên |
| C | `city` | văn bản | Thành phố |
| D | `segment` | văn bản | Consumer, Business hoặc Education |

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

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:B13** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi khách hàng một dòng đáp án, theo thứ tự của sheet `customers`; `customer_id` là tham chiếu tới `customers!A2`, `customers!A3`…

## Yêu cầu

- Đơn được sắp theo ngày nên đơn gần nhất là kết quả khớp **cuối cùng**: XLOOKUP với `search_mode` **-1** (tìm từ dưới lên).
- Khách chưa có đơn nào hiện **0** (if_not_found).
- Cả hai vùng đều **tuyệt đối**.

## Kết quả

Bảng đáp án (vùng A1:B13), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `customer_id` | `customer_id` ở cùng dòng của `customers` |
| 2 | `last_order_id` | order_id của đơn gần nhất của khách, hoặc 0 |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (12/12 dòng)

| customer_id | last_order_id |
|---|---|
| 231 | 74060 |
| 128 | 74075 |
| 245 | 0 |
| 294 | 74072 |
| 263 | 74068 |
| 256 | 74071 |
| 173 | 74064 |
| 389 | 74073 |
| 321 | 74074 |
| 390 | 0 |
| 181 | 74059 |
| 228 | 0 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `XLOOKUP` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
