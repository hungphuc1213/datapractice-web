## Cách làm

1. `RANK.EQ(số, vùng, thứ_tự)`: thứ tự 0 (hoặc bỏ trống) xếp số lớn nhất là hạng 1.
2. `=RANK.EQ(stores!C2,stores!$C$2:$C$9,0)`.
3. Rồi `=IF(B2<=3,"Top 3","Others")`; kéo xuống dòng 9.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=stores!A2",
  "B2": "=RANK.EQ(stores!C2,stores!$C$2:$C$9,0)",
  "C2": "=IF(B2<=3,\"Top 3\",\"Others\")",
  "A3": "=stores!A3",
  "B3": "=RANK.EQ(stores!C3,stores!$C$2:$C$9,0)",
  "C3": "=IF(B3<=3,\"Top 3\",\"Others\")",
  "A4": "=stores!A4",
  "B4": "=RANK.EQ(stores!C4,stores!$C$2:$C$9,0)",
  "C4": "=IF(B4<=3,\"Top 3\",\"Others\")",
  "A5": "=stores!A5",
  "B5": "=RANK.EQ(stores!C5,stores!$C$2:$C$9,0)",
  "C5": "=IF(B5<=3,\"Top 3\",\"Others\")",
  "A6": "=stores!A6",
  "B6": "=RANK.EQ(stores!C6,stores!$C$2:$C$9,0)",
  "C6": "=IF(B6<=3,\"Top 3\",\"Others\")",
  "A7": "=stores!A7",
  "B7": "=RANK.EQ(stores!C7,stores!$C$2:$C$9,0)",
  "C7": "=IF(B7<=3,\"Top 3\",\"Others\")",
  "A8": "=stores!A8",
  "B8": "=RANK.EQ(stores!C8,stores!$C$2:$C$9,0)",
  "C8": "=IF(B8<=3,\"Top 3\",\"Others\")",
  "A9": "=stores!A9",
  "B9": "=RANK.EQ(stores!C9,stores!$C$2:$C$9,0)",
  "C9": "=IF(B9<=3,\"Top 3\",\"Others\")"
}
```

## Lỗi thường gặp

- Xếp hạng tăng dần (order 1) -> hạng 1 phải là doanh thu cao nhất
- Dùng vùng tương đối -> kéo xuống nó co lại thành C3:C10, C4:C11… và bỏ mất các cửa hàng phía trên
- Dùng < 3 -> hạng 3 vẫn thuộc top 3

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
