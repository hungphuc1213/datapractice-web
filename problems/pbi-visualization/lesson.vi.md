# Trực quan hóa dữ liệu

Measure đúng mới chỉ là một nửa: người xem cần **nhìn ra câu trả lời trong vài giây**. Chủ đề này giúp bạn chọn đúng visual cho từng câu hỏi, dùng slicer và tương tác giữa các visual, định dạng cho dễ đọc, và bố cục một trang dashboard gọn gàng.

## Bài 19. Chọn đúng visual

Bắt đầu từ **câu hỏi**, không bắt đầu từ biểu đồ:

| Câu hỏi | Visual nên dùng | Ví dụ UrbanCart |
|---|---|---|
| Một con số chính là bao nhiêu? | **Card** (hoặc KPI) | Revenue 2025 |
| Thay đổi theo thời gian ra sao? | **Line chart** | Revenue theo tháng, kèm Revenue LY |
| Nhóm nào lớn nhất / nhỏ nhất? | **Bar chart** (ngang), sắp giảm dần | Revenue theo category, theo thành phố |
| Mỗi phần chiếm bao nhiêu trong tổng? | **Bar chart 100%** hoặc **donut** (tối đa 4-5 phần) | Tỷ trọng các kênh |
| Cần xem số chi tiết nhiều chiều? | **Table / Matrix** | Revenue theo năm × tháng |

Một số nguyên tắc:

- Bar chart ngang dễ đọc tên dài (tên thành phố, sản phẩm) hơn column chart.
- Trục giá trị của bar / column chart phải bắt đầu từ 0.
- Donut chỉ nên dùng khi có ít phần; nhiều phần thì dùng bar chart.
- Line chart dùng cho thời gian liên tục; đừng nối các category bằng đường.

> **[Ảnh cần chụp]** Cùng dữ liệu Revenue theo category vẽ bằng pie chart và bar chart sắp giảm dần, đặt cạnh nhau.

## Bài 20. Slicer và tương tác

**Slicer** là bộ lọc người xem tự bấm. Thêm slicer: visual **Slicer**, kéo một cột của dimension vào (`dim_date[Year]`, `dim_product[category]`, `dim_customer[city]`).

Nhiều slicer cùng lúc kết hợp theo **AND**: chọn 2025, Fashion và Da Nang thì mọi visual chỉ tính các đơn thỏa cả ba điều kiện.

Bộ lọc có ba cấp trong pane **Filters**:

| Cấp | Áp dụng cho |
|---|---|
| Filters on this visual | Chỉ visual đang chọn |
| Filters on this page | Mọi visual trong trang |
| Filters on all pages | Cả report |

**Tương tác giữa các visual:** bấm vào một cột của biểu đồ sẽ lọc (hoặc tô sáng) các visual khác. Để chỉnh: chọn visual nguồn → **Format → Edit interactions**, rồi chọn biểu tượng *Filter*, *Highlight* hoặc *None* trên từng visual còn lại. Nếu một card "không chịu đổi" khi bấm slicer, gần như chắc chắn tương tác của nó đang là *None*.

> **[Ảnh cần chụp]** Chế độ Edit interactions với ba biểu tượng Filter / Highlight / None hiện trên các visual.

## Bài 21. Định dạng

Định dạng tốt làm số liệu dễ đọc, không phải để trang trí:

- **Data label:** bật cho bar chart để người xem không phải dò trục. Với line chart, chỉ bật ở điểm cuối hoặc điểm quan trọng.
- **Đơn vị:** dùng Display units (Millions, Billions) cho visual tổng quan; giữ số đầy đủ trong table chi tiết.
- **Conditional formatting:** trong table / matrix, chọn cột → **Cell elements** → *Background color* hoặc *Data bars*, hoặc *Font color* theo quy tắc (VD: YoY % âm tô đỏ, dương tô xanh).
- **Tiêu đề visual** nói được câu trả lời, ví dụ "Electronics chiếm hơn 1/3 doanh thu 2025" thay vì "Revenue by category".
- **Bỏ bớt:** tắt gridline, viền và nền không cần thiết; giới hạn 2-3 màu, một màu nhấn cho điểm quan trọng.

## Bài 22. Bố cục một trang dashboard

Bố cục chuẩn cho trang tổng quan (đọc theo hình chữ Z, từ trái sang phải, trên xuống dưới):

```
┌──────────────────────────────────────────────────────┐
│ Tiêu đề trang                     Slicer: Year, Channel│
├──────────┬──────────┬──────────┬─────────────────────┤
│ Revenue  │ Orders   │ AOV      │ Margin %            │  ← hàng KPI card
├──────────┴──────────┴──────────┴─────────────────────┤
│ Line chart: Revenue theo tháng vs năm trước           │  ← xu hướng
├──────────────────────────┬───────────────────────────┤
│ Bar: Revenue theo category│ Bar: Revenue theo city    │  ← phân rã
└──────────────────────────┴───────────────────────────┘
```

- Thông tin quan trọng nhất ở **góc trên bên trái**.
- **Căn lưới:** View → bật *Gridlines* và *Snap to grid*; các visual cùng hàng có cùng chiều cao.
- Tối đa khoảng **6-8 visual** một trang. Nhiều hơn thì tách trang.
- Dùng **theme** thống nhất (View → Themes) thay vì chỉnh màu từng visual.

Chủ đề 6 sẽ dựng đúng trang này cho UrbanCart năm 2025.

> **[Ảnh cần chụp]** Một dashboard hoàn chỉnh theo bố cục trên (có thể chụp sau khi làm xong Case study ở chủ đề 6).
