# Ảnh chụp nhanh tồn kho

> Chủ đề: **Nền tảng bảng tính & tham chiếu ô** · Độ khó: **khó** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **TrailNest**, một cửa hàng đồ dã ngoại (hư cấu) có một cửa hàng online và một cửa hàng trực tiếp. Chủ cửa hàng lưu mọi thứ trong một workbook và nhờ bạn viết vài công thức. Trước buổi gặp ngân hàng, chủ cửa hàng muốn bốn con số tóm tắt tình hình kho.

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

Điền công thức vào các ô được tô màu **A2:D2** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột.

## Yêu cầu

- `total_units` = tổng `stock_qty`; `inventory_cost` = Σ (`stock_qty` × `unit_cost`) **theo từng dòng**, bằng một công thức `SUMPRODUCT` (không cột phụ).
- `weighted_unit_cost` = `inventory_cost` ÷ `total_units`, làm tròn 2 chữ số thập phân: sản phẩm nhiều hàng nặng ký hơn.
- `avg_unit_price` = trung bình **cộng** của `unit_price` (bảng giá, không theo số lượng tồn), làm tròn 2 chữ số thập phân.

## Kết quả

Bảng đáp án (vùng A1:D2), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `total_units` | Tổng `stock_qty` |
| 2 | `inventory_cost` | Σ `stock_qty` × `unit_cost` trên mọi sản phẩm (không làm tròn) |
| 3 | `avg_unit_price` | Trung bình cộng `unit_price`, 2 chữ số thập phân |
| 4 | `weighted_unit_cost` | `inventory_cost` ÷ `total_units`: giá vốn bình quân của một đơn vị tồn kho, 2 chữ số thập phân |

**Thứ tự dòng:** Một dòng (dòng 2).

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| total_units | inventory_cost | avg_unit_price | weighted_unit_cost |
|---|---|---|---|
| 326 | 30697.09 | 154.98 | 94.16 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SUMPRODUCT` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
