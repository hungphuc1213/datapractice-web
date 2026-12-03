## Cách làm

1. Dòng 2 của Answer là tháng 2: `=monthly!A3` và `=ROUND(monthly!D3/monthly!D2-1,4)`.
2. Cả hai tham chiếu đều tương đối, nên khi kéo xuống chúng thành D4/D3, D5/D4…
3. Tăng trưởng âm là sụt giảm: −0.05 = −5%.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=monthly!A3",
  "A3": "=monthly!A4",
  "A4": "=monthly!A5",
  "A5": "=monthly!A6",
  "A6": "=monthly!A7",
  "A7": "=monthly!A8",
  "A8": "=monthly!A9",
  "A9": "=monthly!A10",
  "A10": "=monthly!A11",
  "A11": "=monthly!A12",
  "A12": "=monthly!A13",
  "B2": "=ROUND(monthly!D3/monthly!D2-1,4)",
  "B3": "=ROUND(monthly!D4/monthly!D3-1,4)",
  "B4": "=ROUND(monthly!D5/monthly!D4-1,4)",
  "B5": "=ROUND(monthly!D6/monthly!D5-1,4)",
  "B6": "=ROUND(monthly!D7/monthly!D6-1,4)",
  "B7": "=ROUND(monthly!D8/monthly!D7-1,4)",
  "B8": "=ROUND(monthly!D9/monthly!D8-1,4)",
  "B9": "=ROUND(monthly!D10/monthly!D9-1,4)",
  "B10": "=ROUND(monthly!D11/monthly!D10-1,4)",
  "B11": "=ROUND(monthly!D12/monthly!D11-1,4)",
  "B12": "=ROUND(monthly!D13/monthly!D12-1,4)"
}
```

## Lỗi thường gặp

- Chia phần thay đổi cho tháng hiện tại -> tăng trưởng được đo so với tháng trước
- Cố định tháng trước ($D$2) -> tháng nào cũng bị so với tháng 1
- Làm tròn 2 chữ số -> tăng trưởng 3.47% (0.0347) cần 4 chữ số thập phân

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
