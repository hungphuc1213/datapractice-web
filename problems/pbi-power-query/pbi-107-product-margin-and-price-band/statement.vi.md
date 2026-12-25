# Tính unit margin và price band

> Khóa: **Power BI Fundamentals** · Chủ đề: **Chuẩn hóa dữ liệu với Power Query** · Độ khó: **dễ** · Dạng bài: **Power Query**

## Bối cảnh

Team merchandising lên kế hoạch khuyến mãi theo phân khúc giá. Họ cần unit margin của từng sản phẩm và một price band để phân nhóm.

![Bảng products và tab Add column.](/pbi/pq-add-column.webp)

## Yêu cầu

- Bắt đầu từ `products`.
- **Custom Column** `margin` = `[list_price] - [unit_cost]`.
- **Conditional Column** `price_band`: `Budget` nếu `list_price` < 500000, nếu không thì `Mid-range` nếu `list_price` < 2000000, còn lại `Premium`.
- Giữ `product_id`, `margin`, `price_band`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `product_id`, `margin`, `price_band` (thứ tự dòng không quan trọng). Bảng nguồn: `products` (xem tab *Data*).

