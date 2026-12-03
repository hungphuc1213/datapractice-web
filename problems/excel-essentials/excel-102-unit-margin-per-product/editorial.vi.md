## Cách làm

1. Ở `A2` gõ `=products!A2`: ô hiện mã sản phẩm đầu tiên.
2. Ở `B2` gõ `=products!E2-products!D2` (giá bán trừ giá vốn của cùng dòng).
3. Chọn `A2:B11` rồi kéo xuống. Tham chiếu không có `$` là **tương đối**: sang dòng 3 chúng thành `products!A3`, `products!E3-products!D3`, cứ thế tiếp.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=products!A2",
  "B2": "=products!E2-products!D2",
  "A3": "=products!A3",
  "B3": "=products!E3-products!D3",
  "A4": "=products!A4",
  "B4": "=products!E4-products!D4",
  "A5": "=products!A5",
  "B5": "=products!E5-products!D5",
  "A6": "=products!A6",
  "B6": "=products!E6-products!D6",
  "A7": "=products!A7",
  "B7": "=products!E7-products!D7",
  "A8": "=products!A8",
  "B8": "=products!E8-products!D8",
  "A9": "=products!A9",
  "B9": "=products!E9-products!D9",
  "A10": "=products!A10",
  "B10": "=products!E10-products!D10",
  "A11": "=products!A11",
  "B11": "=products!E11-products!D11"
}
```

## Lỗi thường gặp

- Bắt đầu từ products!A3 -> mỗi product_id lệch một dòng so với lãi của nó
- Lấy giá vốn trừ giá bán -> mọi giá trị lãi bị sai dấu
- Cố định dòng (E$2 - D$2) -> mọi dòng đều hiện lãi của sản phẩm đầu tiên

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
