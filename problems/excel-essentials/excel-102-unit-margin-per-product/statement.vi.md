# Lợi nhuận gộp trên mỗi đơn vị sản phẩm

> Chủ đề: **Nền tảng bảng tính & tham chiếu ô** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **TrailNest**, một cửa hàng đồ dã ngoại (hư cấu) có một cửa hàng online và một cửa hàng trực tiếp. Chủ cửa hàng lưu mọi thứ trong một workbook và nhờ bạn viết vài công thức. Chủ cửa hàng muốn xem từng sản phẩm, mỗi đơn vị lãi bao nhiêu trước các chi phí như tiền thuê.

## Dữ liệu

**Sheet `products`** — 10 sản phẩm ở dòng 2-11 trên mọi test

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `product_id` | số (nguyên) | Mã sản phẩm |
| B | `product_name` | văn bản | Tên sản phẩm |
| C | `category` | văn bản | Nhóm hàng |
| D | `unit_cost` | số (2 chữ số thập phân) | Giá vốn một đơn vị (USD) |
| E | `unit_price` | số (2 chữ số thập phân) | Giá bán một đơn vị (USD, chưa VAT) |
| F | `stock_qty` | số (nguyên) | Số đơn vị trong kho (0 = hết hàng) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:B11** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi sản phẩm một dòng đáp án, theo thứ tự của sheet `products` (dòng 2 của Answer = dòng 2 của `products`); `product_id` là tham chiếu tới `products` (không gõ tay mã).

## Yêu cầu

- `product_id` lấy từ **cùng dòng** của `products`: dòng 2 của Answer hiện `products!A2`, dòng 3 hiện `products!A3`, cứ thế tiếp.
- `unit_margin` = `unit_price` − `unit_cost` (giá bán trừ giá vốn, sản phẩm có lãi thì dương).
- Viết công thức ở dòng 2 rồi **kéo xuống** tới dòng 11 bằng tham chiếu **tương đối**, để mỗi dòng dùng đúng sản phẩm của nó.

## Kết quả

Bảng đáp án (vùng A1:B11), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product_id` | `product_id` ở cùng dòng của `products` |
| 2 | `unit_margin` | `unit_price` − `unit_cost` của sản phẩm đó |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| product_id | unit_margin |
|---|---|
| 610 | 75.22 |
| 611 | 59.19 |
| 614 | 92.19 |
| 615 | 106.9 |
| 618 | 128.7 |
| 619 | 6.88 |
| 622 | 87.37 |
| 623 | 62.74 |
| 626 | 120.92 |
| 627 | 68.35 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
