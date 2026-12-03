## Cách làm

1. `LET(e, SORT(UNIQUE(sales!B2:B21)), …)` đặt tên cho danh sách đã sắp xếp một lần.
2. `SUMIFS(sales!E2:E21,sales!B2:B21,e)` với điều kiện là một mảng cho mỗi sự kiện một tổng, theo thứ tự của `e`.
3. `HSTACK` ghép các cột: `=LET(e,SORT(UNIQUE(sales!B2:B21)),HSTACK(e,SUMIFS(sales!E2:E21,sales!B2:B21,e)))`, chỉ gõ ở A2.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=LET(e,SORT(UNIQUE(sales!B2:B21)),HSTACK(e,SUMIFS(sales!E2:E21,sales!B2:B21,e)))"
}
```

## Lỗi thường gặp

- Không sắp xếp sự kiện -> báo cáo theo A→Z
- Tính tổng trên một danh sách UNIQUE khác chưa sắp xếp -> mỗi tổng nằm cạnh sai sự kiện; hãy dùng lại e
- Cộng số vé -> doanh thu là cột số tiền

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
