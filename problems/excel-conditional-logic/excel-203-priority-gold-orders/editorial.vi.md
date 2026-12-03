## Cách làm

1. `AND(đk1, đk2)` chỉ TRUE khi mọi điều kiện đều TRUE: `AND(orders!B2="Gold",orders!C2>=settings!$B$2)`.
2. Dùng nó làm điều kiện của IF: `=IF(AND(…),"Priority","Normal")`. So sánh chữ trong Excel không phân biệt hoa thường.
3. Kéo xuống tới dòng 13.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IF(AND(orders!B2=\"Gold\",orders!C2>=settings!$B$2),\"Priority\",\"Normal\")",
  "A3": "=orders!A3",
  "B3": "=IF(AND(orders!B3=\"Gold\",orders!C3>=settings!$B$2),\"Priority\",\"Normal\")",
  "A4": "=orders!A4",
  "B4": "=IF(AND(orders!B4=\"Gold\",orders!C4>=settings!$B$2),\"Priority\",\"Normal\")",
  "A5": "=orders!A5",
  "B5": "=IF(AND(orders!B5=\"Gold\",orders!C5>=settings!$B$2),\"Priority\",\"Normal\")",
  "A6": "=orders!A6",
  "B6": "=IF(AND(orders!B6=\"Gold\",orders!C6>=settings!$B$2),\"Priority\",\"Normal\")",
  "A7": "=orders!A7",
  "B7": "=IF(AND(orders!B7=\"Gold\",orders!C7>=settings!$B$2),\"Priority\",\"Normal\")",
  "A8": "=orders!A8",
  "B8": "=IF(AND(orders!B8=\"Gold\",orders!C8>=settings!$B$2),\"Priority\",\"Normal\")",
  "A9": "=orders!A9",
  "B9": "=IF(AND(orders!B9=\"Gold\",orders!C9>=settings!$B$2),\"Priority\",\"Normal\")",
  "A10": "=orders!A10",
  "B10": "=IF(AND(orders!B10=\"Gold\",orders!C10>=settings!$B$2),\"Priority\",\"Normal\")",
  "A11": "=orders!A11",
  "B11": "=IF(AND(orders!B11=\"Gold\",orders!C11>=settings!$B$2),\"Priority\",\"Normal\")",
  "A12": "=orders!A12",
  "B12": "=IF(AND(orders!B12=\"Gold\",orders!C12>=settings!$B$2),\"Priority\",\"Normal\")",
  "A13": "=orders!A13",
  "B13": "=IF(AND(orders!B13=\"Gold\",orders!C13>=settings!$B$2),\"Priority\",\"Normal\")"
}
```

## Lỗi thường gặp

- Dùng OR -> mọi đơn Gold và mọi đơn lớn đều thành Priority; cần cả hai điều kiện
- Dùng > -> giỏ hàng Gold đúng bằng big_order_min vẫn là đơn lớn
- Viết settings!B2 không có $ -> dưới dòng 2 ngưỡng là ô trống nên mọi đơn Gold đều đạt

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
