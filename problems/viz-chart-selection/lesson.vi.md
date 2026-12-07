# Chọn biểu đồ

Chọn biểu đồ chính là chọn câu hỏi. Hãy bắt đầu từ điều bạn muốn người đọc thấy — một phép so sánh, một xu hướng, một tỷ trọng — rồi loại biểu đồ sẽ theo sau.

## 1. Tám nhóm biểu đồ

| Nhóm | Câu hỏi trả lời | Dữ liệu | Biểu đồ điển hình |
|---|---|---|---|
| **Comparison (so sánh)** | Các nhóm khác nhau thế nào, nhóm nào đứng đầu? | Rời rạc hoặc liên tục | Bar, column, grouped bar |
| **Data over time (theo thời gian)** | Thay đổi ra sao, xu hướng là gì? | Liên tục | Line, area, timeline, Gantt |
| **Proportions (tỷ lệ)** | Mỗi phần lớn cỡ nào, độ lớn so với nhau ra sao? | Rời rạc, phân loại | Pie, donut, stacked bar, treemap |
| **Parts-to-a-whole (thành phần của tổng)** | Các phần cộng lại thành tổng thế nào? | Rời rạc, phân loại | Stacked bar/column, 100% stacked, waterfall |
| **Correlations (tương quan)** | Một biến có biến động cùng biến khác không? | Mọi loại | Scatter, bubble, heatmap |
| **Distribution (phân phối)** | Giá trị trải ra thế nào, hình dạng ra sao? | Liên tục | Histogram, box plot, density |
| **Flow (dòng chảy)** | Đối tượng di chuyển qua một quy trình thế nào? | Chữ / phân loại | Sankey, funnel, flowchart |
| **Connections (kết nối)** | Các đối tượng liên kết với nhau trong mạng lưới thế nào? | Mọi loại | Network diagram, chord |

![Tám nhóm biểu đồ](/lessons/viz-chart-selection/chart-families.svg)

## 2. Bốn lựa chọn kinh điển

**Bar hay column.** Cả hai đều so sánh các nhóm. Dùng **bar ngang** khi tên nhóm dài hoặc có nhiều nhóm (nhãn vẫn dễ đọc, dễ xếp hạng từ trên xuống). Dùng **column** khi có ít nhóm với nhãn ngắn, hoặc khi các nhóm là các kỳ thời gian.

**Line hay area.** Cả hai đều thể hiện thay đổi theo thời gian. **Line** tốt nhất cho xu hướng chính xác và để so sánh nhiều chuỗi. **Area** nhấn mạnh khối lượng hoặc tổng lũy kế; stacked area cho thấy mỗi phần đóng góp thế nào theo thời gian, nhưng quá 3–4 chuỗi xếp chồng thì rất khó đọc.

**Pie hay stacked bar.** **Pie** phù hợp với một tổng duy nhất có 2–5 phần, trong đó có một phần nổi bật. Muốn so sánh tỷ trọng **giữa nhiều nhóm** hoặc nhiều kỳ, hoặc khi có nhiều phần, hãy dùng **stacked bar** (100%): so độ dài dễ hơn so góc.

**Bubble hay scatter.** **Scatter plot** thể hiện quan hệ giữa hai biến số. **Bubble chart** thêm biến thứ ba bằng kích thước bong bóng; chỉ dùng khi biến thứ ba thật sự quan trọng, vì rất khó so kích thước một cách chính xác.

## 3. Lối đi ngắn để chọn biểu đồ

1. Trục x là thời gian? → line (xu hướng) hoặc column (ít kỳ).
2. So sánh các nhóm? → bar/column, đã sắp xếp.
3. Tỷ trọng của một tổng? → một tổng: pie (≤5 phần) hoặc bar; nhiều tổng: 100% stacked bar.
4. Quan hệ giữa hai chỉ số? → scatter (bubble nếu có biến thứ ba).
5. Độ trải của giá trị? → histogram hoặc box plot.
6. Các bước của quy trình hay sự chuyển trạng thái? → funnel hoặc Sankey.

![Lối đi ngắn để chọn biểu đồ](/lessons/viz-chart-selection/decision-path.svg)

## 4. Một biểu đồ, một thông điệp

Nếu một biểu đồ cố thể hiện cùng lúc xu hướng, xếp hạng và tỷ trọng, hãy tách ra. Một slide chứa tối đa hai biểu đồ, và mỗi biểu đồ nên chứng minh một ý của tagline.

## Ghi nhớ

- Chọn nhóm biểu đồ từ câu hỏi: so sánh, thời gian, tỷ lệ, thành phần của tổng, tương quan, phân phối, dòng chảy, kết nối.
- Bar ngang cho nhãn dài và xếp hạng; line cho xu hướng; stacked bar để so tỷ trọng giữa các nhóm.
- Chỉ dùng bubble khi biến thứ ba quan trọng.
