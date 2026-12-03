# Markup và biên lợi nhuận

> Chủ đề: **Nền tảng bảng tính & tham chiếu ô** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **TrailNest**, một cửa hàng đồ dã ngoại (hư cấu) có một cửa hàng online và một cửa hàng trực tiếp. Chủ cửa hàng lưu mọi thứ trong một workbook và nhờ bạn viết vài công thức. Nhà cung cấp nói về **markup** (lợi nhuận trên giá vốn), chủ cửa hàng nói về **biên lợi nhuận** (lợi nhuận trên giá bán). Bạn đặt hai chỉ số cạnh nhau.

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

Điền công thức vào các ô được tô màu **A2:C11** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi sản phẩm một dòng đáp án, theo thứ tự của sheet `products` (dòng 2 của Answer = dòng 2 của `products`); `product_id` là tham chiếu tới `products` (không gõ tay mã).

## Yêu cầu

- `markup_pct` chia lợi nhuận cho **giá vốn**, `margin_pct` chia lợi nhuận cho **giá bán**.
- Lợi nhuận là (`unit_price` − `unit_cost`): đặt trong **dấu ngoặc** trước khi chia.
- Cả hai ở dạng **số thập phân** làm tròn **4 chữ số** (0.4250 hiển thị 42.50%): không nhân với 100.

## Kết quả

Bảng đáp án (vùng A1:C11), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product_id` | `product_id` ở cùng dòng của `products` |
| 2 | `markup_pct` | (`unit_price` − `unit_cost`) ÷ `unit_cost`, 4 chữ số thập phân |
| 3 | `margin_pct` | (`unit_price` − `unit_cost`) ÷ `unit_price`, 4 chữ số thập phân |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| product_id | markup_pct | margin_pct |
|---|---|---|
| 780 | 0.9979 | 0.4995 |
| 781 | 0.4074 | 0.2895 |
| 784 | 0.861 | 0.4627 |
| 785 | 0.908 | 0.4759 |
| 786 | 0.3559 | 0.2625 |
| 790 | 0.3276 | 0.2467 |
| 791 | 1.0213 | 0.5053 |
| 792 | 0.924 | 0.4802 |
| 793 | 0.628 | 0.3857 |
| 794 | 1.1324 | 0.531 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
