## Cách làm

1. `=ROUND(orders!C2/orders!D2,2)` chạy tốt cho tới khi gặp dòng 0 món: lúc đó Excel trả về `#DIV/0!`.
2. `IFERROR(giá trị, giá trị nếu lỗi)` trả về giá trị, hoặc giá trị thay thế khi bị lỗi: `=IFERROR(ROUND(orders!C2/orders!D2,2),0)`.
3. Kéo xuống tới dòng 13.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IFERROR(ROUND(orders!C2/orders!D2,2),0)",
  "A3": "=orders!A3",
  "B3": "=IFERROR(ROUND(orders!C3/orders!D3,2),0)",
  "A4": "=orders!A4",
  "B4": "=IFERROR(ROUND(orders!C4/orders!D4,2),0)",
  "A5": "=orders!A5",
  "B5": "=IFERROR(ROUND(orders!C5/orders!D5,2),0)",
  "A6": "=orders!A6",
  "B6": "=IFERROR(ROUND(orders!C6/orders!D6,2),0)",
  "A7": "=orders!A7",
  "B7": "=IFERROR(ROUND(orders!C7/orders!D7,2),0)",
  "A8": "=orders!A8",
  "B8": "=IFERROR(ROUND(orders!C8/orders!D8,2),0)",
  "A9": "=orders!A9",
  "B9": "=IFERROR(ROUND(orders!C9/orders!D9,2),0)",
  "A10": "=orders!A10",
  "B10": "=IFERROR(ROUND(orders!C10/orders!D10,2),0)",
  "A11": "=orders!A11",
  "B11": "=IFERROR(ROUND(orders!C11/orders!D11,2),0)",
  "A12": "=orders!A12",
  "B12": "=IFERROR(ROUND(orders!C12/orders!D12,2),0)",
  "A13": "=orders!A13",
  "B13": "=IFERROR(ROUND(orders!C13/orders!D13,2),0)"
}
```

## Lỗi thường gặp

- Lấy số món chia cho giá trị -> phải là giá trị chia cho số món
- Không bắt lỗi -> đơn thẻ quà tặng (0 món) hiện #DIV/0!
- Không làm tròn -> giá trị mỗi món hiển thị 2 chữ số thập phân

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
