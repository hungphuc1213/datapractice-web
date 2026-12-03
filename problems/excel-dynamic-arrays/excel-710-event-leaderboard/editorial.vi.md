## Cách làm

1. `UNIQUE(sales!B2:B21)` là danh sách; `SUMIFS(sales!E2:E21,sales!B2:B21,UNIQUE(sales!B2:B21))` là tổng của từng phần tử trong danh sách đó, cùng thứ tự.
2. `LET(e, …, t, …)` đặt tên cho danh sách và tổng của nó; `HSTACK(e, t)` dựng bảng 2 cột.
3. A2: `=LET(e,UNIQUE(sales!B2:B21),t,SUMIFS(sales!E2:E21,sales!B2:B21,e),SORTBY(HSTACK(e,t),t,-1))` sắp cả bảng theo tổng.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=LET(e,UNIQUE(sales!B2:B21),t,SUMIFS(sales!E2:E21,sales!B2:B21,e),SORTBY(HSTACK(e,t),t,-1))"
}
```

## Lỗi thường gặp

- Dùng cột sự kiện gốc thay vì UNIQUE -> mỗi sự kiện xuất hiện một lần cho mỗi đơn
- Sắp A→Z -> bảng xếp hạng được sắp theo tổng doanh thu, cao nhất đứng đầu
- Sắp sự kiện nhưng không sắp tổng -> mỗi tổng nằm cạnh sai sự kiện; phải sắp hai cột cùng nhau

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
