# Logic điều kiện

Quy tắc kinh doanh đầy chữ "nếu": miễn phí giao **nếu** giỏ hàng đủ lớn, tặng voucher **nếu** đơn giao trễ. Chủ đề này biến các quy tắc đó thành công thức bạn viết một lần ở dòng 2 rồi kéo xuống.

## 1. IF

```text
=IF(điều kiện, giá trị nếu đúng, giá trị nếu sai)
=IF(orders!C2>=settings!$A$2,"Free","Paid")
```

- **Điều kiện** là một phép so sánh cho ra TRUE hoặc FALSE: `=`, `<>` (khác), `>`, `>=`, `<`, `<=`.
- Kết quả dạng chữ đặt trong ngoặc kép. So sánh chữ không phân biệt hoa thường: `"gold"="Gold"` là TRUE.
- Ngưỡng nằm ở ô settings, tham chiếu có `$` để đứng yên khi kéo xuống.

**Ranh giới rất quan trọng.** "Miễn phí từ 50 USD" nghĩa là `>= 50`; "lớn hơn 50" nghĩa là `> 50`. Test case ở đây luôn có một giá trị nằm đúng trên ngưỡng.

## 2. IF lồng nhau và IFS

Khi có nhiều hơn hai kết quả, đặt một IF vào phần "ngược lại":

![IF lồng nhau như một bậc thang quyết định](/lessons/excel-conditional-logic/nested-if-ladder.svg)

```text
=IF(orders!I2<=orders!H2,"On time",IF(orders!I2-orders!H2<=10,"Slightly late","Late"))
```

`IFS` viết cùng ý đó thành danh sách phẳng các cặp (điều kiện, giá trị). Excel trả về giá trị của điều kiện TRUE **đầu tiên**:

```text
=IFS(orders!F2="","No rating", orders!F2>=5,"Excellent", orders!F2>=4,"Good", orders!F2>=3,"Fair", TRUE,"Poor")
```

Hai quy tắc với IFS:

1. **Sắp xếp** điều kiện từ cụ thể nhất / ngưỡng cao nhất xuống thấp nhất. Đặt `>=3` trước sẽ bắt luôn cả 4 và 5.
2. Kết thúc bằng `TRUE, giá trị` làm "ngược lại". Thiếu nó, dòng không khớp điều kiện nào sẽ trả về `#N/A`.

## 3. AND, OR, NOT

| Hàm | TRUE khi | Ví dụ |
|---|---|---|
| `AND(đk1, đk2, …)` | mọi điều kiện đều TRUE | Gold **và** giỏ hàng lớn |
| `OR(đk1, đk2, …)` | có ít nhất một điều kiện TRUE | bị hủy **hoặc** đánh giá thấp |
| `NOT(đk)` | điều kiện là FALSE | `NOT(orders!G2="Cancelled")` |

```text
=IF(AND(orders!B2="Gold",orders!C2>=settings!$B$2),"Priority","Normal")
```

## 4. Ô trống trong điều kiện

Ô trống hành xử như **0** khi so sánh số và như `""` khi so sánh chữ. Vì vậy `F2<=2` là TRUE khi đánh giá bị trống. Nếu ô trống nghĩa là "chưa biết", hãy kiểm tra nó trước hoặc chặn lại:

```text
=AND(orders!F2<>"",orders!F2<=2)          đánh giá thấp, loại ô trống
=COUNTBLANK(orders!C2:E2)>0               thiếu ít nhất một trường bắt buộc
```

## 5. SWITCH

`SWITCH` so **một** giá trị với danh sách giá trị chính xác, có thể thêm giá trị mặc định ở cuối:

```text
=SWITCH(orders!B2,"Gold",0.1,"Silver",0.05,0)
```

Dùng cho tra cứu theo nhãn chính xác (hạng -> tỷ lệ, mã -> tên). Với khoảng số (>= 100…) hãy dùng IFS.

## 6. IFERROR và IFNA

![IFERROR và IFNA](/lessons/excel-conditional-logic/iferror-vs-ifna.svg)

```text
=IFERROR(ROUND(orders!C2/orders!D2,2),0)     0 thay cho #DIV/0! khi items = 0
```

`IFERROR` che **mọi** lỗi, kể cả lỗi thật như gõ sai tên sheet. Chỉ dùng cho lỗi bạn đã lường trước (chia cho 0) và chọn giá trị thay thế có chủ đích: 0, `""` hoặc một nhãn. `IFNA` chỉ bắt `#N/A` (dùng với hàm tra cứu ở các chủ đề sau).

## 7. Kiểm tra trước khi nộp

- Mọi ngưỡng là tham chiếu có `$`, không phải số gõ tay.
- `>` hay `>=`: đọc đề từng chữ.
- Trường hợp đặc biệt (bị hủy, ô trống, số 0) được kiểm tra **trước** quy tắc chung.
- IFS kết thúc bằng `TRUE, …`; SWITCH có giá trị mặc định.
