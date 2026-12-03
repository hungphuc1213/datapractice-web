## Cách làm

1. Các đối số của XLOOKUP: `XLOOKUP(khóa, vùng_tìm, vùng_trả, nếu_không_thấy, match_mode, search_mode)`.
2. `match_mode` 0 = chính xác, `search_mode` -1 = bắt đầu từ dòng cuối.
3. `=XLOOKUP(customers!A2,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)`, kéo xuống dòng 13.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=customers!A2",
  "B2": "=XLOOKUP(customers!A2,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A3": "=customers!A3",
  "B3": "=XLOOKUP(customers!A3,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A4": "=customers!A4",
  "B4": "=XLOOKUP(customers!A4,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A5": "=customers!A5",
  "B5": "=XLOOKUP(customers!A5,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A6": "=customers!A6",
  "B6": "=XLOOKUP(customers!A6,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A7": "=customers!A7",
  "B7": "=XLOOKUP(customers!A7,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A8": "=customers!A8",
  "B8": "=XLOOKUP(customers!A8,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A9": "=customers!A9",
  "B9": "=XLOOKUP(customers!A9,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A10": "=customers!A10",
  "B10": "=XLOOKUP(customers!A10,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A11": "=customers!A11",
  "B11": "=XLOOKUP(customers!A11,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A12": "=customers!A12",
  "B12": "=XLOOKUP(customers!A12,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A13": "=customers!A13",
  "B13": "=XLOOKUP(customers!A13,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)"
}
```

## Lỗi thường gặp

- Tìm từ trên xuống -> trả về đơn ĐẦU TIÊN của khách; đơn được sắp theo ngày nên đơn gần nhất là kết quả khớp cuối cùng
- Thiếu if_not_found -> khách chưa có đơn hiện #N/A thay vì 0
- Dùng vùng tương đối -> kéo xuống chúng trượt qua các đơn đầu

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
