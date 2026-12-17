# Lãi gộp và phân khúc giá sản phẩm

> Khóa: **Power BI Fundamentals** · Chủ đề: **Get Data & Power Query** · Độ khó: **dễ** · Dạng bài: **Power Query**

## Bối cảnh

Team merchandising muốn biết, với mỗi sản phẩm, lãi gộp trên một đơn vị và phân khúc giá để lên kế hoạch khuyến mãi.

## Yêu cầu

- Bắt đầu từ `products`.
- **Custom Column** `margin` = `[list_price] - [unit_cost]`.
- **Conditional Column** `price_band`: `Budget` nếu `list_price` < 500000, nếu không thì `Mid-range` nếu `list_price` < 2000000, còn lại `Premium`.
- Giữ `product_id`, `margin`, `price_band`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `product_id`, `margin`, `price_band` (thứ tự dòng không quan trọng). Bảng nguồn: `products` (xem tab *Data*).

