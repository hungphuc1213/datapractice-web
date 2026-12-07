# Vì sao cần biểu đồ tốt & 3 nguyên tắc

Nhìn một biểu đồ trong năm giây: bạn có nói được nó nói về điều gì không? Nếu không, biểu đồ đã thất bại, dù số liệu có đúng đến đâu. Khóa học này giúp bạn làm ra những biểu đồ và slide trả lời được câu hỏi đó ngay lập tức.

## 1. Vì sao một biểu đồ tốt lại quan trọng

Dữ liệu, câu chuyện và hình ảnh đi cùng nhau. Khi phần hình ảnh yếu, ba điều xảy ra:

- **Người xem ít tương tác (limited engagement)**: họ bỏ qua sau cái nhìn đầu tiên.
- **Khó liên kết thông tin**: người xem không thấy được xu hướng hay phép so sánh mà bạn đã thấy.
- **Thiếu độ tin cậy**: biểu đồ rối hoặc bị bóp méo khiến người ta nghi ngờ cả phân tích phía sau.

## 2. Data visualization là gì

> **Data visualization = Information design + Knowledge compression**

Data visualization thể hiện thông tin dưới dạng hình ảnh để kể một câu chuyện phục vụ ra quyết định. Nó biến thông tin dày đặc, phức tạp thành hình ảnh giúp dễ **so sánh** các giá trị và **kể câu chuyện**, dù chỉ vài điểm dữ liệu hay một bộ dữ liệu lớn nhiều biến.

- *Information design*: chọn thứ cần thể hiện và sắp xếp sao cho mắt tìm thấy ngay.
- *Knowledge compression*: thay một bảng 200 con số bằng một hình dạng người đọc hiểu trong vài giây.

## 3. Ba nguyên tắc

| Nguyên tắc | Ý nghĩa | Áp dụng thực tế |
|---|---|---|
| **Accurate (chính xác)** | Ưu tiên độ chính xác, rõ ràng và trung thực; không bao giờ bóp méo dữ liệu | Cột bắt đầu từ 0, trục có nhãn, không cắt bớt để phóng đại thay đổi |
| **Helpful (hữu ích)** | Giúp người xem đi qua dữ liệu với ngữ cảnh, nhấn mạnh việc khám phá và so sánh | Tiêu đề nêu thông điệp, điểm nhấn, mốc so sánh, chú thích sự kiện |
| **Scalable (linh hoạt)** | Thích nghi với các kích thước màn hình và nhu cầu khác nhau về độ sâu, độ phức tạp | Vẫn đọc được trên điện thoại; chi tiết để ở tooltip, appendix hoặc drill-down |

![Chính xác, hữu ích, linh hoạt](/lessons/viz-principles/three-principles.svg)

Chính xác là ưu tiên số một: một biểu đồ hữu ích nhưng gây hiểu lầm còn tệ hơn không có biểu đồ.

## 4. Những cách biểu đồ thường bóp méo dữ liệu

- Biểu đồ cột có trục y bắt đầu từ 900 thay vì 0 khiến chênh lệch 3% trông như gấp đôi.
- Hai trục y với thang đo khác nhau gợi ra một mối quan hệ thực chất chỉ do cách chọn thang đo.
- Số lũy kế mà không ghi rõ: đường lũy kế lúc nào cũng đi lên.
- Hiệu ứng 3D và phối cảnh làm miếng bánh phía trước trông to hơn.
- Các mốc thời gian trên trục x không đều (thiếu tháng) che mất một lần sụt giảm.

![Trục bị cắt phóng đại thay đổi](/lessons/viz-principles/truncated-axis.svg)

## 5. Kiểm tra nhanh trước khi chia sẻ biểu đồ

1. Sau 5 giây, người xem có nói được thông điệp chính trong một câu không?
2. Thông điệp có còn giữ nguyên nếu trục bắt đầu từ 0 và hiện đủ mọi kỳ không?
3. Có thứ gì trên biểu đồ (gridline, màu, nhãn) không giúp gì cho thông điệp không?
4. Biểu đồ có còn đọc được trên màn hình nhỏ nhất mà người xem sẽ dùng không?

## Ghi nhớ

- Biểu đồ phải hiểu được trong vài giây; nếu không, nó làm mất sự chú ý và độ tin cậy.
- Data visualization nén tri thức thành một hình ảnh được thiết kế cho một quyết định.
- Accurate, Helpful, Scalable — theo đúng thứ tự ưu tiên đó.
