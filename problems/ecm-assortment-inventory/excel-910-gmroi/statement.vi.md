# GMROI: tồn kho sinh lời bao nhiêu?

> Chủ đề: **Danh mục hàng và tồn kho** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Hai ngành hàng có cùng margin, nhưng một ngành cần lượng tồn gấp ba. GMROI cho biết mỗi đồng tồn kho mang về bao nhiêu lợi nhuận gộp.

## Dữ liệu

**Sheet `categories`** — 7 ngành hàng ở dòng 2-8

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `category` | văn bản | Ngành hàng |
| B | `net_sales` | số (nguyên) | Doanh thu thuần cả năm (triệu VND) |
| C | `cogs` | số (nguyên) | Giá vốn hàng bán |
| D | `avg_inventory` | số (nguyên) | Tồn kho bình quân theo giá vốn |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `target_gmroi` | numeric(8,4) | GMROI mục tiêu |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D8** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `categories` một dòng đáp án; `category` là tham chiếu tới `categories!A2`, `categories!A3`…

## Yêu cầu

- `margin_pct` = (doanh thu − giá vốn) ÷ **doanh thu**, 4 chữ số.
- `gmroi` = **lợi nhuận gộp** ÷ tồn kho bình quân theo giá vốn, 2 chữ số.
- `verdict` = `Grow` khi `gmroi` ≥ `target_gmroi` (một thiết lập cho mọi dòng), ngược lại `Review`.

## Kết quả

Bảng đáp án (vùng A1:D8), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `category` | Ngành hàng |
| 2 | `margin_pct` | lợi nhuận gộp ÷ doanh thu thuần, 4 chữ số |
| 3 | `gmroi` | lợi nhuận gộp ÷ tồn kho bình quân, 2 chữ số |
| 4 | `verdict` | Grow hoặc Review |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (7/7 dòng)

| category | margin_pct | gmroi | verdict |
|---|---|---|---|
| Beauty | 0.2599 | 0.7 | Review |
| Toys | 0.4535 | 3.42 | Grow |
| Kitchen | 0.388 | 2.6 | Grow |
| Garden | 0.3267 | 1.8 | Grow |
| Sport | 0.2091 | 2.62 | Grow |
| Books | 0.438 | 2.6 | Grow |
| Pets | 0.4303 | 0.7 | Review |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND`, `IF` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
