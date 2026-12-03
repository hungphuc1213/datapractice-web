## Cách làm

1. `INDEX(ma_trận, số_dòng, số_cột)` trả về một ô của vùng hai chiều.
2. Tìm dòng bằng `MATCH(orders!E2,rates!$A$2:$A$5,0)` và cột bằng `MATCH(orders!F2,rates!$B$1:$D$1,0)`.
3. `=INDEX(rates!$B$2:$D$5,MATCH(…vùng…),MATCH(…cân nặng…))`, rồi kéo xuống.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E2,rates!$A$2:$A$5,0),MATCH(orders!F2,rates!$B$1:$D$1,0))",
  "A3": "=orders!A3",
  "B3": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E3,rates!$A$2:$A$5,0),MATCH(orders!F3,rates!$B$1:$D$1,0))",
  "A4": "=orders!A4",
  "B4": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E4,rates!$A$2:$A$5,0),MATCH(orders!F4,rates!$B$1:$D$1,0))",
  "A5": "=orders!A5",
  "B5": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E5,rates!$A$2:$A$5,0),MATCH(orders!F5,rates!$B$1:$D$1,0))",
  "A6": "=orders!A6",
  "B6": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E6,rates!$A$2:$A$5,0),MATCH(orders!F6,rates!$B$1:$D$1,0))",
  "A7": "=orders!A7",
  "B7": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E7,rates!$A$2:$A$5,0),MATCH(orders!F7,rates!$B$1:$D$1,0))",
  "A8": "=orders!A8",
  "B8": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E8,rates!$A$2:$A$5,0),MATCH(orders!F8,rates!$B$1:$D$1,0))",
  "A9": "=orders!A9",
  "B9": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E9,rates!$A$2:$A$5,0),MATCH(orders!F9,rates!$B$1:$D$1,0))",
  "A10": "=orders!A10",
  "B10": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E10,rates!$A$2:$A$5,0),MATCH(orders!F10,rates!$B$1:$D$1,0))",
  "A11": "=orders!A11",
  "B11": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E11,rates!$A$2:$A$5,0),MATCH(orders!F11,rates!$B$1:$D$1,0))",
  "A12": "=orders!A12",
  "B12": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E12,rates!$A$2:$A$5,0),MATCH(orders!F12,rates!$B$1:$D$1,0))",
  "A13": "=orders!A13",
  "B13": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E13,rates!$A$2:$A$5,0),MATCH(orders!F13,rates!$B$1:$D$1,0))",
  "A14": "=orders!A14",
  "B14": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E14,rates!$A$2:$A$5,0),MATCH(orders!F14,rates!$B$1:$D$1,0))",
  "A15": "=orders!A15",
  "B15": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E15,rates!$A$2:$A$5,0),MATCH(orders!F15,rates!$B$1:$D$1,0))",
  "A16": "=orders!A16",
  "B16": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E16,rates!$A$2:$A$5,0),MATCH(orders!F16,rates!$B$1:$D$1,0))",
  "A17": "=orders!A17",
  "B17": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E17,rates!$A$2:$A$5,0),MATCH(orders!F17,rates!$B$1:$D$1,0))",
  "A18": "=orders!A18",
  "B18": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E18,rates!$A$2:$A$5,0),MATCH(orders!F18,rates!$B$1:$D$1,0))",
  "A19": "=orders!A19",
  "B19": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E19,rates!$A$2:$A$5,0),MATCH(orders!F19,rates!$B$1:$D$1,0))",
  "A20": "=orders!A20",
  "B20": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E20,rates!$A$2:$A$5,0),MATCH(orders!F20,rates!$B$1:$D$1,0))",
  "A21": "=orders!A21",
  "B21": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E21,rates!$A$2:$A$5,0),MATCH(orders!F21,rates!$B$1:$D$1,0))"
}
```

## Lỗi thường gặp

- Đổi chỗ hai MATCH -> vị trí vùng bị dùng làm cột và nhóm cân nặng làm dòng
- Tìm nhóm cân nặng trong rates!A1:D1 trong khi INDEX bắt đầu từ cột B -> mọi mức phí lệch sang trái một cột
- Dùng vùng tương đối -> kéo xuống, ma trận và danh sách vùng bị trượt

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
