## Cách làm

1. Excel tính theo thứ tự thông thường: `*` và `/` trước `+` và `−`. Đặt lợi nhuận trong ngoặc: `(products!E2-products!D2)`.
2. `B2`: `=ROUND((products!E2-products!D2)/products!D2,4)`; `C2`: cùng lợi nhuận chia cho `products!E2`.
3. Kéo xuống. Với sản phẩm có lãi, biên lợi nhuận luôn nhỏ hơn markup.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=products!A2",
  "B2": "=ROUND((products!E2-products!D2)/products!D2,4)",
  "C2": "=ROUND((products!E2-products!D2)/products!E2,4)",
  "A3": "=products!A3",
  "B3": "=ROUND((products!E3-products!D3)/products!D3,4)",
  "C3": "=ROUND((products!E3-products!D3)/products!E3,4)",
  "A4": "=products!A4",
  "B4": "=ROUND((products!E4-products!D4)/products!D4,4)",
  "C4": "=ROUND((products!E4-products!D4)/products!E4,4)",
  "A5": "=products!A5",
  "B5": "=ROUND((products!E5-products!D5)/products!D5,4)",
  "C5": "=ROUND((products!E5-products!D5)/products!E5,4)",
  "A6": "=products!A6",
  "B6": "=ROUND((products!E6-products!D6)/products!D6,4)",
  "C6": "=ROUND((products!E6-products!D6)/products!E6,4)",
  "A7": "=products!A7",
  "B7": "=ROUND((products!E7-products!D7)/products!D7,4)",
  "C7": "=ROUND((products!E7-products!D7)/products!E7,4)",
  "A8": "=products!A8",
  "B8": "=ROUND((products!E8-products!D8)/products!D8,4)",
  "C8": "=ROUND((products!E8-products!D8)/products!E8,4)",
  "A9": "=products!A9",
  "B9": "=ROUND((products!E9-products!D9)/products!D9,4)",
  "C9": "=ROUND((products!E9-products!D9)/products!E9,4)",
  "A10": "=products!A10",
  "B10": "=ROUND((products!E10-products!D10)/products!D10,4)",
  "C10": "=ROUND((products!E10-products!D10)/products!E10,4)",
  "A11": "=products!A11",
  "B11": "=ROUND((products!E11-products!D11)/products!D11,4)",
  "C11": "=ROUND((products!E11-products!D11)/products!E11,4)"
}
```

## Lỗi thường gặp

- Đảo mẫu số -> markup chia lợi nhuận cho giá vốn, biên lợi nhuận chia cho giá bán
- Quên dấu ngoặc: E2-D2/D2 thực hiện phép chia trước -> (E2-D2)/D2
- Nhân với 100 -> giữ số thập phân (0.4250); định dạng % chỉ là cách hiển thị

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
