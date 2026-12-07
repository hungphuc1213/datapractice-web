# Visual encoding: hình dạng & màu sắc

**Visual encoding** là quá trình chuyển dữ liệu thành hình ảnh. Mỗi biểu đồ ánh xạ dữ liệu sang các *biến thị giác* — vị trí, độ dài, hình dạng, màu, kích thước, kiểu đường — và chọn chúng sao cho khác biệt quan trọng nhất là khác biệt dễ thấy nhất.

## 1. Biến thị giác

Các thuộc tính đồ họa có thể mã hóa cả dữ liệu **định lượng** (giá, nhiệt độ, tốc độ) lẫn **định tính** (nhóm, hương vị, trạng thái). Các biến thị giác của Bertin (vị trí, kích thước, hình dạng, độ sáng, màu, hướng, kết cấu và các bản mở rộng sau này) là bộ công cụ. Một quy tắc hữu ích: mắt so sánh **vị trí và độ dài** chính xác nhất, sau đó đến góc và diện tích, và cường độ màu kém chính xác nhất. Hãy đặt phép so sánh quan trọng nhất lên vị trí hoặc độ dài.

## 2. Hình dạng và mức độ chi tiết

Hình dạng có thể vui tươi, mềm mại hoặc chính xác, chi tiết. Hãy chọn **mức chi tiết của hình dạng** theo mục đích:

- Dữ liệu để **khám phá kỹ** (dashboard người dùng bấm và rê chuột) cần hình dạng chính xác và đủ lớn để tương tác: vùng chạm đủ to, điểm dữ liệu hiện rõ, có tooltip.
- Dữ liệu để thể hiện **ý chung hay xu hướng** (slide cho buổi họp) có thể dùng hình đơn giản, ít chi tiết: một đường mượt, vài cột, không cần đánh dấu từng điểm.

## 3. Bốn cách dùng màu

| Cách dùng | Màu làm gì | Ví dụ |
|---|---|---|
| **Phân biệt nhóm** | Mỗi nhóm một sắc màu khác nhau | Mỗi kênh một màu: App, Web, Cửa hàng |
| **Thể hiện độ lớn** | Thang từ nhạt đến đậm cho giá trị thấp đến cao | Heatmap số đơn theo giờ và ngày |
| **Làm nổi bật dữ liệu** | Một màu mạnh, phần còn lại màu xám | Tháng không đạt KPI màu đỏ, các tháng khác màu xám |
| **Thể hiện ý nghĩa** | Màu có ý nghĩa đã được quy ước | Xanh = vượt mục tiêu, đỏ = dưới mục tiêu |

![Bốn cách dùng màu](/lessons/viz-shape-color/colour-uses.svg)

## 4. Quy tắc dùng màu

- **Dùng màu nhấn tiết chế.** Màu chỉ thu hút mắt khi phần lớn biểu đồ là màu trung tính. Dùng quá nhiều màu nhấn sẽ gây phân tán và cản trở sự tập trung.
- **Giữ quy ước màu nhất quán.** Một nhóm giữ nguyên một màu trên mọi biểu đồ của bộ slide; thiết lập bảng màu một lần (trong BI tool, cài data styles trước khi dựng).
- **Không quá nhiều màu.** Hơn 5–6 màu phân loại sẽ khó phân biệt; gộp các nhóm nhỏ thành "Other" hoặc dùng nhãn.
- **Dùng đúng loại bảng màu.** Categorical cho nhóm, sequential (một sắc, nhạt → đậm) cho độ lớn, diverging (hai sắc quanh một điểm giữa) cho trên/dưới mục tiêu hoặc 0.
- **Tôn trọng ý nghĩa.** Không dùng màu đỏ cho kết quả tốt; đừng chỉ dựa vào đỏ và xanh lá cho người mù màu — hãy thêm nhãn hoặc icon.
- **Độ tương phản.** Các chuỗi phải phân biệt được; chữ trên nền màu phải đọc được.

## 5. Làm mới nhanh một biểu đồ

Trước: mười cột mười màu, chú giải cầu vồng, hiệu ứng 3D. Sau: cột đã sắp xếp, tất cả màu xám trừ cột mà tagline nhắc tới, có nhãn trực tiếp, bỏ chú giải. Cùng dữ liệu, thông điệp hiện ra trong hai giây.

![Làm mới một biểu đồ](/lessons/viz-shape-color/makeover.svg)

## Ghi nhớ

- Mã hóa phép so sánh quan trọng nhất bằng vị trí hoặc độ dài.
- Mức chi tiết của hình dạng theo mục đích: chính xác để khám phá, đơn giản để thể hiện xu hướng chung.
- Màu có bốn nhiệm vụ: nhóm, độ lớn, điểm nhấn, ý nghĩa — và hiệu quả nhất khi dùng tiết chế, nhất quán.
