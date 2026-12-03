# Tên khách hàng với VLOOKUP

> Chủ đề: **Tra cứu & tham chiếu** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **DeskHub**, một cửa hàng online bán đồ văn phòng (hư cấu). Đơn hàng chỉ lưu mã; tên, giá và biểu phí nằm ở các sheet khác, nên phần lớn báo cáo bắt đầu bằng một phép tra cứu. Phiếu đóng gói phải in tên khách hàng.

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

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:B21** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi đơn một dòng đáp án, theo thứ tự của sheet `orders` (dòng 2 của Answer = dòng 2 của `orders`); `order_id` là tham chiếu tới `orders!A2`, `orders!A3`…

## Yêu cầu

- Khớp chính xác: đối số thứ 4 của VLOOKUP là **FALSE** (danh sách khách hàng không được sắp xếp).
- Bảng tra là **tuyệt đối**: `customers!$A$2:$D$13`, giống nhau cho mọi đơn.
- Trả về cột thứ **2** của bảng (`customer_name`).

## Kết quả

Bảng đáp án (vùng A1:B21), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | `order_id` ở cùng dòng của `orders` |
| 2 | `customer_name` | Tên khách hàng của đơn |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (20/20 dòng)

| order_id | customer_name |
|---|---|
| 75490 | Thao Nguyen |
| 75491 | Nam Tran |
| 75492 | Binh Pham |
| 75493 | Nam Vo |
| 75494 | Vy Hoang |
| 75495 | Vy Hoang |
| 75496 | Khanh Hoang |
| 75497 | Nam Tran |
| 75498 | Vy Dang |
| 75499 | Thao Nguyen |
| 75500 | Nam Pham |
| 75501 | Vy Hoang |
| 75502 | Vy Hoang |
| 75503 | Quan Vo |
| 75504 | Vy Hoang |
| 75505 | Vy Hoang |
| 75506 | Khanh Hoang |
| 75507 | Minh Tran |
| 75508 | Vy Hoang |
| 75509 | Binh Pham |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `VLOOKUP` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
