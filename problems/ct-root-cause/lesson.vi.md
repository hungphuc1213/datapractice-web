# Tìm nguyên nhân gốc

Sửa triệu chứng thì vấn đề sẽ quay lại. Các công cụ tìm nguyên nhân gốc đẩy bạn vượt qua lời giải thích đầu tiên để đến nguyên nhân bạn thật sự có thể xử lý.

## 1. Triệu chứng và nguyên nhân

- **Triệu chứng**: điều bạn quan sát được. "Dashboard thiếu dữ liệu ngày hôm qua."
- **Nguyên nhân**: vì sao nó xảy ra. "Job pipeline lỗi sau một sự cố nền tảng."

Xử lý triệu chứng (refresh tay dashboard) hôm nay ổn, ngày mai lại hỏng.

## 2. 5WHY

Hỏi "tại sao?" lặp lại — thường khoảng năm lần — đến khi gặp một nguyên nhân có thể sửa bằng thay đổi quy trình.

![Chuỗi 5WHY](/lessons/ct-root-cause/five-whys.svg)

**Ví dụ: khách phàn nàn về thu ngân**

| Cấp | Câu trả lời |
|---|---|
| Vấn đề | Khách phàn nàn thu ngân nói chuyện riêng thay vì trả lời câu hỏi của họ |
| Why 1 | Thu ngân không chú ý đến yêu cầu của khách khi thanh toán |
| Why 2 | Thu ngân không nhận ra hành vi đó gây khó chịu cho khách |
| Why 3 | Thu ngân không biết hành vi nào là phù hợp; không ai chỉ cho họ |
| Why 4 | Họ chưa được đào tạo đầy đủ về quy trình; buổi đánh giá thử việc trong 2 tuần đầu bị bỏ qua |

- Giải pháp **không có** 5WHY: thay thu ngân. (Người tiếp theo sẽ lặp lại y hệt.)
- Giải pháp **có** 5WHY: rà soát chương trình đào tạo và siết quy trình đánh giá thử việc.

**Ví dụ dữ liệu**: dashboard thiếu dữ liệu → bảng nguồn chưa cập nhật → dữ liệu raw chưa cập nhật → pipeline bị lỗi → sự cố nền tảng. Cách sửa: cảnh báo và tự chạy lại cho pipeline, không phải refresh tay.

Mẹo: mỗi "tại sao" dựa trên bằng chứng, không đoán mò; một vấn đề có thể rẽ thành nhiều nguyên nhân; dừng khi nguyên nhân là thứ bạn kiểm soát được.

## 3. Biểu đồ xương cá (Ishikawa, 6M)

Đặt vấn đề ở đầu cá và brainstorm nguyên nhân theo sáu xương:

![Biểu đồ xương cá với 6M](/lessons/ct-root-cause/fishbone.svg)

| M | Ví dụ cho "giao hàng trễ" |
|---|---|
| **Man** (con người) | Thiếu tài xế cuối tuần |
| **Machine** (máy móc) | Phần mềm điều phối tuyến cũ |
| **Method** (phương pháp) | Đơn chỉ được gom hai lần một ngày |
| **Material** (vật tư) | Thiếu bao bì đóng gói |
| **Measurement** (đo lường) | Thời gian giao tính từ lúc xuất kho, không phải từ lúc đặt |
| **Mother nature** (môi trường) | Ngập do mùa mưa |

Xương cá giúp bạn xét đủ các nhóm trước khi nhảy đến lời giải thích mình thích; nó kết hợp tốt với 5WHY trên những xương có khả năng nhất.

## 4. Pareto 80/20

Thường khoảng 80% hệ quả đến từ khoảng 20% nguyên nhân. Đếm phàn nàn theo lý do, sắp giảm dần, và vẽ % lũy kế:

![Biểu đồ Pareto các lý do khiếu nại](/lessons/ct-root-cause/pareto.svg)

- "Giao trễ" 45%, "giao sai hàng" 25%, "hư hỏng" 12%, khác 18%.
- Hai lý do đầu giải thích 70% — sửa chúng trước.

Pareto cho biết **tập trung vào đâu**; 5WHY và xương cá cho biết **tại sao**.

## Ghi nhớ

- Tách triệu chứng khỏi nguyên nhân; sửa nguyên nhân.
- 5WHY đào theo chiều dọc đến nguyên nhân hành động được; xương cá quét nguyên nhân theo 6 nhóm.
- Pareto xếp hạng nguyên nhân để tập trung vào số ít quan trọng nhất.
