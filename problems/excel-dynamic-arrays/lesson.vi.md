# Mảng động

Công thức cổ điển trả về một giá trị cho mỗi ô, nên kết quả 20 dòng cần 20 công thức. Công thức **mảng động** trả về nhiều giá trị từ một ô: kết quả **tràn** xuống các ô bên dưới và bên phải, và tự co giãn khi dữ liệu thay đổi.

## 1. Tràn (spill)

![Công thức mảng động tràn kết quả](/lessons/excel-dynamic-arrays/spill.svg)

```text
A2: =SORT(UNIQUE(sales!B2:B21))
```

- Gõ công thức ở **một** ô. Vùng tràn có viền xanh; chỉ A2 chứa công thức.
- Nếu có ô chắn đường không trống, kết quả là `#SPILL!`: hãy xóa ô chắn.
- `A2#` tham chiếu tới **toàn bộ** vùng tràn bắt đầu ở A2, dù nó lớn bao nhiêu.

## 2. Các hàm chính

| Hàm | Trả về |
|---|---|
| `UNIQUE(mảng)` | mỗi giá trị khác nhau một lần (theo thứ tự xuất hiện đầu tiên) |
| `SORT(mảng, [cột], [1/-1])` | bản sao đã sắp xếp (cột = số thứ tự cột trong mảng) |
| `SORTBY(mảng, khóa1, thứ_tự1, khóa2, thứ_tự2…)` | sắp theo các vùng khác (không cần hiển thị) |
| `FILTER(mảng, điều_kiện, [nếu_rỗng])` | các dòng có điều kiện TRUE |
| `SEQUENCE(số_dòng, [số_cột], [bắt_đầu], [bước])` | một dãy số (hoặc ngày) |
| `TAKE(mảng, n)` / `DROP(mảng, n)` | n dòng đầu / mọi dòng trừ n dòng đầu |
| `LET(tên, giá_trị, …, kết_quả)` | đặt tên cho kết quả trung gian trong công thức |
| `HSTACK(a, b…)` / `VSTACK(a, b…)` | ghép mảng cạnh nhau / chồng lên nhau |

## 3. Điều kiện của FILTER

`điều_kiện` là một mảng TRUE/FALSE có **cùng các dòng** với dữ liệu. Ghép điều kiện bằng phép tính:

```text
=FILTER(sales!A2:D21, (sales!C2:C21="HCMC")*(sales!D2:D21>=4), "None")     VÀ = *
=FILTER(sales!A2:D21, (sales!C2:C21="HCMC")+(sales!C2:C21="Hue"), "None")   HOẶC = +
```

`AND()` / `OR()` gộp cả mảng thành một giá trị TRUE/FALSE nên không dùng được ở đây. Luôn điền `nếu_rỗng`, nếu không kết quả rỗng sẽ là `#CALC!`.

## 4. Báo cáo tự mở rộng

Dựng cả báo cáo trong **một** công thức: đặt tên cho danh sách bằng `LET`, tính một giá trị cho mỗi phần tử, ghép các cột bằng `HSTACK`.

![Báo cáo tự mở rộng](/lessons/excel-dynamic-arrays/growing-report.svg)

```text
A2: =LET(e, SORT(UNIQUE(sales!B2:B21)), HSTACK(e, SUMIFS(sales!E2:E21, sales!B2:B21, e)))
```

Điều kiện của SUMIFS là một mảng (`e`), nên nó trả về mỗi sự kiện một tổng, cùng thứ tự với `e`.

Bảng xếp hạng sắp theo tổng — sắp hai cột **cùng nhau**:

```text
=LET(e, UNIQUE(sales!B2:B21), t, SUMIFS(sales!E2:E21, sales!B2:B21, e), SORTBY(HSTACK(e, t), t, -1))
```

Trong Excel trên máy, bạn cũng có thể viết công thức thứ hai cạnh vùng tràn, `B2: =SUMIFS(…, A2#)`. Trên web này, hệ thống chấm tính mọi công thức trong một lượt, nên công thức đọc `A2#` có thể thấy vùng rỗng: hãy dùng mẫu một công thức ở trên.

## 5. Thứ tự thực hiện

Thứ tự lồng hàm rất quan trọng: `TAKE(SORT(dữ_liệu,5,-1), 3)` là top 3; `SORT(TAKE(dữ_liệu,3),5,-1)` là 3 dòng đầu sheet, đã sắp xếp.

## 6. Ngày với SEQUENCE

Ngày là số, nên `SEQUENCE(7, 1, ngày_bắt_đầu, 1)` liệt kê 7 ngày liên tiếp. Kết hợp với `SUMIFS(…, cột_ngày, A2#)` để có một giá trị cho mọi ngày, kể cả ngày không có dữ liệu.
