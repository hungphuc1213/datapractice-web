# Dữ liệu & doanh nghiệp data-driven

Mỗi lần chạm vào app, thanh toán bằng thẻ hay quét mã giao hàng đều để lại một bản ghi. Công việc của Data Analyst là biến những bản ghi đó thành quyết định. Bài này giới thiệu các khái niệm dùng xuyên suốt khóa học: data, information, insight, quyết định dựa trên dữ liệu và mức độ trưởng thành dữ liệu (data maturity).

## 1. Data, information, insight

Ba từ này hay bị dùng lẫn lộn, nhưng thực ra là ba cấp độ khác nhau.

![Từ data đến information, insight và hành động](/lessons/fnd-data-driven/dikw.svg)

| Cấp độ | Là gì | Ví dụ (chuỗi cà phê) |
|---|---|---|
| **Data** | Dữ kiện thô, ghi lại ngay khi sự việc xảy ra, chưa có ngữ cảnh | `order_id=8812, store=Q1, item=latte, price=55000, time=08:03` |
| **Information** | Data đã được sắp xếp, tổng hợp hoặc đặt vào ngữ cảnh | "Cửa hàng Q1 bán 1.240 ly latte tuần trước, ít hơn tuần trước đó 18%" |
| **Insight** | Giải thích **vì sao** và **điều đó có ý nghĩa gì** cho quyết định | "Doanh số Q1 giảm vì tòa văn phòng bên cạnh chuyển sang làm remote thứ Sáu; nên dời khuyến mãi sáng thứ Sáu sang sáng thứ Ba, khi văn phòng vẫn đông" |

Cách kiểm tra nhanh: information trả lời **chuyện gì đã xảy ra**. Insight trả lời thêm **vì sao** và **vậy thì sao (so what)**: người đọc có thể hành động dựa trên nó.

> Insight không phải là một con số to hơn. "Doanh thu đạt 2,4 tỷ đồng" là information. "Doanh thu tăng chỉ nhờ một đơn B2B lớn; khách lẻ đang mua ít đi" là insight.

## 2. Quyết định dựa trên dữ liệu (data-driven decision)

Một doanh nghiệp **data-driven** khi các quyết định quan trọng được đưa ra dựa trên bằng chứng, thay vì chỉ dựa vào cảm tính, chức vụ hay người nói to nhất trong phòng họp. Điều đó không có nghĩa là "bỏ qua kinh nghiệm", mà là:

1. Nêu rõ quyết định và câu hỏi ("Có nên mở cửa hàng thứ hai ở Thủ Đức không?").
2. Thống nhất những con số nào sẽ làm thay đổi câu trả lời (lượng khách qua lại, giá thuê, doanh số của cửa hàng tương tự).
3. Xem dữ liệu, kiểm tra độ tin cậy, rồi mới quyết định.
4. Đo lại kết quả sau khi làm và rút kinh nghiệm.

Những kiểu ngược lại rất thường gặp:

- **HiPPO** (Highest Paid Person's Opinion): sếp quyết trước, dữ liệu được lấy sau để biện minh.
- **Data theatre**: dashboard ở khắp nơi, nhưng không ai thay đổi quyết định vì chúng.
- **Analysis paralysis**: chờ dữ liệu hoàn hảo mới dám quyết.

## 3. Mức độ trưởng thành dữ liệu (data maturity)

Data maturity mô tả doanh nghiệp dùng dữ liệu tốt đến đâu. Một thang 5 bậc đơn giản:

![Các bậc trưởng thành dữ liệu](/lessons/fnd-data-driven/maturity.svg)

| Bậc | Dấu hiệu thường gặp |
|---|---|
| 1. **Ad hoc** | Dữ liệu nằm trong file Excel cá nhân; mỗi team một con số; báo cáo làm tay khi có người hỏi. |
| 2. **Reporting** | Có báo cáo định kỳ tuần / tháng, chủ yếu mô tả chuyện đã xảy ra. |
| 3. **Centralised** | Có data warehouse làm nguồn sự thật duy nhất (single source of truth); KPI có định nghĩa thống nhất; dashboard tự phục vụ (self-service). |
| 4. **Analytical** | Các team giải thích được *vì sao* chỉ số thay đổi, chạy A/B test, phân khúc khách hàng. |
| 5. **Data-driven culture** | Dữ liệu có mặt trong mọi quyết định; mô hình dự báo và tự động hóa dùng trong vận hành hằng ngày. |

Một cửa hàng nhỏ ở bậc 1 hoặc 2 vẫn ổn. Một app fintech có hàng triệu người dùng thì không: chỉ một định nghĩa sai về "người dùng hoạt động" cũng có thể làm mọi team hiểu sai.

## 4. Vì sao điều này quan trọng với analyst

- Bạn sẽ thường nhận câu hỏi dưới dạng yêu cầu lấy dữ liệu ("Kéo cho anh doanh số theo cửa hàng"). Giá trị của bạn là biến nó thành information, rồi thành insight.
- Biết doanh nghiệp đang ở bậc nào giúp bạn đoán trước công việc: ở bậc 1, phần lớn thời gian là làm sạch và đối chiếu số liệu; ở bậc 4, bạn dành nhiều thời gian hơn cho thử nghiệm và giải thích.

## Ghi nhớ

- Data = dữ kiện thô; information = data đã được sắp xếp; insight = vì sao + vậy thì sao.
- Data-driven nghĩa là quyết định gắn với bằng chứng đã thống nhất từ trước, và được đo lại sau đó.
- Data maturity đi từ bảng tính rời rạc đến văn hóa data-driven; mỗi bậc thay đổi công việc hằng ngày của analyst.
