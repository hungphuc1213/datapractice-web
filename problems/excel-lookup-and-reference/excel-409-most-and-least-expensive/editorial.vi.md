## Cách làm

1. `MAX(giá)` cho giá cao nhất nhưng không cho biết là sản phẩm nào.
2. `MATCH(MAX(giá), giá, 0)` cho vị trí của nó; `INDEX(tên, vị_trí)` cho tên.
3. Làm tương tự với MIN cho sản phẩm rẻ nhất.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=INDEX(products!$B$2:$B$11,MATCH(MAX(products!$D$2:$D$11),products!$D$2:$D$11,0))",
  "B2": "=MAX(products!$D$2:$D$11)",
  "C2": "=INDEX(products!$B$2:$B$11,MATCH(MIN(products!$D$2:$D$11),products!$D$2:$D$11,0))"
}
```

## Lỗi thường gặp

- Dùng MAX(giá) làm số dòng -> MAX cho ra một mức giá, không phải vị trí; hãy tìm vị trí bằng MATCH
- INDEX bắt đầu từ products!B1 (tiêu đề) trong khi MATCH bắt đầu ở dòng 2 -> tên bị lệch lên một dòng
- Dùng MAX cho sản phẩm rẻ nhất -> rẻ nhất là MIN

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
