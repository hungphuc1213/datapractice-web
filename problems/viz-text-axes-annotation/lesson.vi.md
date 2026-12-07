# Đường nét, chữ, trục, chú giải & annotation

Khi loại biểu đồ và màu sắc đã đúng, các chi tiết sẽ quyết định biểu đồ đọc được trong hai giây hay hai mươi giây: kiểu đường, chữ, trục, chú giải và annotation.

## 1. Đường nét

Đường trên biểu đồ thể hiện các đặc điểm của dữ liệu: **cấp bậc, điểm nhấn và phép so sánh**. Có thể định dạng bằng nét đứt hoặc độ mờ khác nhau:

- **Nét liền** cho giá trị thực tế, **nét đứt** cho mục tiêu, dự báo hoặc mốc so sánh.
- **Đậm hoàn toàn** cho chuỗi bạn đang nói tới, **mờ đi** (giảm opacity) cho các chuỗi làm nền.
- Đường dày hơn cho chuỗi chính, mảnh hơn cho phần còn lại.

## 2. Chữ: một cấp bậc rõ ràng

Chữ dùng để gắn nhãn các thành phần: (1) tiêu đề biểu đồ, (2) nhãn dữ liệu, (3) nhãn trục, (4) chú giải. **Tiêu đề** có cấp bậc cao nhất; **nhãn trục và chú giải** thấp nhất. Thang tham khảo (một font, độ đậm thường):

![Cấp bậc chữ rõ ràng trên biểu đồ](/lessons/viz-text-axes-annotation/text-hierarchy.svg)

| Thành phần | Cỡ chữ |
|---|---|
| Tiêu đề biểu đồ | 18pt (tiêu đề phụ 14pt) |
| Nhãn dữ liệu (con số chính) | 22pt (nhãn phụ 14pt) |
| Nhãn trục | 12pt |
| Nhãn chú giải | 12pt |

Con số được nhấn mạnh có thể là chữ lớn nhất trên biểu đồ: nó chính là thông điệp. Tiêu đề và độ đậm khác nhau giúp báo hiệu mức độ quan trọng, nhưng hãy dùng tiết chế với ít kiểu chữ.

## 3. Trục

Trục có nhãn cho biết **thang đo và phạm vi** của dữ liệu.

- **Biểu đồ cột bắt đầu từ 0.** Độ dài cột mã hóa giá trị; baseline lớn hơn 0 làm chênh lệch trông lớn hơn thực tế. (Biểu đồ đường có thể phóng to trục y để thấy biến động, miễn là trục có nhãn rõ.)
- **Chỉ gắn nhãn những gì có ích.** Nhãn trục nên phản ánh insight quan trọng nhất, được dùng nhất quán trong cả báo cáo và không cản trở việc đọc. Nhiều khi có thể bỏ hẳn trục y và gắn nhãn trực tiếp lên cột.
- **Giữ chữ nằm ngang.** Nhãn xoay nghiêng hoặc dọc rất khó đọc; nếu tên nhóm dài, hãy đổi sang bar ngang.
- **Bỏ gridline** hoặc làm thật mờ; trên slide, chúng hiếm khi thêm thông tin.

## 4. Chú giải (legend)

Chú giải cho biết màu và hình dạng nghĩa là gì. Đặt chú giải **gần dữ liệu**, theo đúng thứ tự các chuỗi, hoặc thay bằng **nhãn trực tiếp** ở cuối mỗi đường hoặc trên mỗi cột — người đọc không phải nhìn qua nhìn lại.

## 5. Annotation

Annotation chỉ vào **điểm dữ liệu, outlier và sự kiện đáng chú ý**: "Ra mắt chiến dịch", "Nghỉ Tết", "Pipeline lỗi". Nó biến biểu đồ thành một lời giải thích: người đọc không chỉ thấy doanh thu tăng vọt mà còn biết vì sao. Mỗi annotation nên ngắn, đặt sát điểm cần nói và dùng màu trầm, trừ khi đó là thông điệp chính.

![Chú thích một sự kiện](/lessons/viz-text-axes-annotation/annotation.svg)

## 6. Tiêu đề nêu thông điệp

Thay tiêu đề mô tả ("Doanh thu theo tháng") bằng tiêu đề nêu insight: "Doanh thu tăng 18% sau khi ra mắt lại app". Tiêu đề là thứ được đọc đầu tiên và nên nói luôn kết luận.

## Ghi nhớ

- Nét liền/nét đứt và độ mờ tạo cấp bậc giữa đường thực tế, mục tiêu và đường làm nền.
- Tiêu đề > nhãn dữ liệu > nhãn trục và chú giải; một font, ít kiểu chữ.
- Cột bắt đầu từ 0, nhãn nằm ngang, bỏ gridline.
- Nhãn trực tiếp tốt hơn chú giải; annotation giải thích lý do.
