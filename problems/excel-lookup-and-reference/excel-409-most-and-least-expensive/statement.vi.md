# Sản phẩm đắt nhất và rẻ nhất

> Chủ đề: **Tra cứu & tham chiếu** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **DeskHub**, một cửa hàng online bán đồ văn phòng (hư cấu). Đơn hàng chỉ lưu mã; tên, giá và biểu phí nằm ở các sheet khác, nên phần lớn báo cáo bắt đầu bằng một phép tra cứu. Bản tin giới thiệu sản phẩm đắt nhất và rẻ nhất của danh mục.

## Dữ liệu

**Sheet `products`** — 10 sản phẩm ở dòng 2-11 (sản phẩm ngừng bán không còn trong danh sách)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `product_code` | văn bản | Mã sản phẩm |
| B | `product_name` | văn bản | Tên sản phẩm |
| C | `category` | văn bản | Nhóm hàng |
| D | `unit_price` | số (2 chữ số thập phân) | Giá một đơn vị (USD) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:C2** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột.

## Yêu cầu

- `MAX` cho **mức giá** cao nhất; **vị trí** của nó lấy bằng `MATCH(MAX(giá), giá, 0)`, rồi `INDEX` mới trả về tên.
- INDEX trên cột tên dùng đúng các dòng của cột giá (`2:11`).
- `cheapest_product` dùng **MIN**.

## Kết quả

Bảng đáp án (vùng A1:C2), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `top_product` | Tên sản phẩm đắt nhất |
| 2 | `top_price` | unit_price của nó |
| 3 | `cheapest_product` | Tên sản phẩm rẻ nhất |

**Thứ tự dòng:** Một dòng (dòng 2).

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| top_product | top_price | cheapest_product |
|---|---|---|
| Ergonomic Chair | 280.21 | Monitor Arm |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `INDEX`, `MATCH` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
