## Cách làm

1. Chênh lệch (tuyệt đối) và tăng trưởng (tương đối) trả lời hai câu hỏi khác nhau: bao nhiêu và nhanh tới đâu.
2. `=stores!C2-stores!F2` và `=ROUND(stores!C2/stores!F2-1,4)`.
3. Năm ngoái trống làm phép chia bị lỗi: `=IFERROR(ROUND(stores!C2/stores!F2-1,4),"New")`.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=stores!A2",
  "B2": "=stores!C2-stores!F2",
  "C2": "=IFERROR(ROUND(stores!C2/stores!F2-1,4),\"New\")",
  "A3": "=stores!A3",
  "B3": "=stores!C3-stores!F3",
  "C3": "=IFERROR(ROUND(stores!C3/stores!F3-1,4),\"New\")",
  "A4": "=stores!A4",
  "B4": "=stores!C4-stores!F4",
  "C4": "=IFERROR(ROUND(stores!C4/stores!F4-1,4),\"New\")",
  "A5": "=stores!A5",
  "B5": "=stores!C5-stores!F5",
  "C5": "=IFERROR(ROUND(stores!C5/stores!F5-1,4),\"New\")",
  "A6": "=stores!A6",
  "B6": "=stores!C6-stores!F6",
  "C6": "=IFERROR(ROUND(stores!C6/stores!F6-1,4),\"New\")",
  "A7": "=stores!A7",
  "B7": "=stores!C7-stores!F7",
  "C7": "=IFERROR(ROUND(stores!C7/stores!F7-1,4),\"New\")",
  "A8": "=stores!A8",
  "B8": "=stores!C8-stores!F8",
  "C8": "=IFERROR(ROUND(stores!C8/stores!F8-1,4),\"New\")",
  "A9": "=stores!A9",
  "B9": "=stores!C9-stores!F9",
  "C9": "=IFERROR(ROUND(stores!C9/stores!F9-1,4),\"New\")"
}
```

## Lỗi thường gặp

- Lấy năm ngoái trừ năm nay -> cửa hàng tăng trưởng phải có chênh lệch dương
- Chia phần thay đổi cho doanh thu năm nay -> tăng trưởng được đo so với năm ngoái
- Không xử lý cửa hàng mới -> năm ngoái trống cho #DIV/0! thay vì "New"

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
