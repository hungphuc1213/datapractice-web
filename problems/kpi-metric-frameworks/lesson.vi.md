# Framework metric: North Star & guardrail

Một công ty đang tăng trưởng theo dõi hàng trăm metric. Nếu không có cấu trúc, team nào cũng tối ưu con số của riêng mình và các con số kéo công ty về nhiều hướng khác nhau. Framework metric sắp xếp chúng thành một hệ thống phân cấp: **một** metric thể hiện giá trị công ty tạo ra, một vài **input metric** mà các team tác động được, và các **guardrail** để không ai "thắng" bằng cách làm hỏng thứ khác.

## 1. North Star Metric (NSM)

North Star là metric duy nhất phản ánh rõ nhất **giá trị khách hàng nhận được** từ sản phẩm và dẫn dắt doanh thu dài hạn.

![North Star, input metric và guardrail metric](/lessons/kpi-metric-frameworks/north-star.svg)

| Sản phẩm | North Star | Vì sao không phải doanh thu? |
|---|---|---|
| Ví điện tử | Số giao dịch thành công trên mỗi người dùng hoạt động tháng (MAU) | Doanh thu có thể tăng nhờ tăng phí trong khi mức sử dụng giảm |
| Video streaming | Số giờ xem mỗi tuần của thuê bao trả phí | Xem là giá trị; doanh thu đến từ việc gia hạn |
| Giao đồ ăn | Số đơn giao đúng giờ mỗi tuần | Giao đúng giờ là điều khách trả tiền để có |
| App học ngoại ngữ | Số người học hoàn thành từ 3 bài mỗi tuần | Bài học hoàn thành = học thật, kéo theo gia hạn |
| B2B SaaS | Số team dùng tính năng cốt lõi hằng tuần | Một tài khoản trả phí mà không ai dùng sẽ churn |

### Tiêu chí của một North Star tốt

1. **Thể hiện giá trị cho khách hàng**: tăng khi khách nhận được nhiều hơn thứ họ cần.
2. **Dẫn dắt doanh thu**: dữ liệu lịch sử cho thấy khi nó tăng, doanh thu tăng sau vài tháng.
3. **Đo được thường xuyên**: tối thiểu hằng tuần, để team thấy tác động của công việc.
4. **Nhiều team cùng tác động được**: product, engineering, marketing và vận hành đều kéo nó lên được.
5. **Khó thổi phồng mà không tạo giá trị**: xem phép thử ở mục 6.

Doanh thu thường **không** phải North Star: nó là kết quả của giá trị, không phải bản thân giá trị. Doanh thu vẫn là KPI tài chính quan trọng đứng cạnh NSM.

## 2. Input metric và metric tree

North Star quá rộng để một team sở hữu, nên được phân rã thành các **input metric**. Một cách phân rã phổ biến dùng bốn chiều:

| Chiều | Câu hỏi | Ví dụ ví điện tử |
|---|---|---|
| Breadth (độ phủ) | Bao nhiêu người nhận được giá trị? | Số người dùng có giao dịch trong tháng |
| Depth (độ sâu) | Mỗi người nhận bao nhiêu giá trị? | Số loại dịch vụ thanh toán mỗi người dùng |
| Frequency (tần suất) | Bao lâu một lần? | Số giao dịch mỗi người dùng có giao dịch trong tháng |
| Efficiency / quality (chất lượng) | Tốt đến đâu? | Payment success rate, thời gian hoàn tất thanh toán |

Vẽ thành cây: NSM ở gốc, input metric bên dưới, mỗi input có owner:

```
Giao dịch thành công / MAU  (North Star)
├── Số người dùng có giao dịch trong tháng   → Team Growth
├── Số giao dịch / người dùng có giao dịch   → Team Product
├── Số merchant chấp nhận ví                 → Team Merchant
└── Payment success rate                     → Team Payments engineering
```

Một metric tree tốt có **liên hệ toán học hoặc nhân quả**: nếu một input cải thiện và các yếu tố khác giữ nguyên, North Star phải cải thiện.

## 3. One Metric That Matters (OMTM)

Trong một giai đoạn ngắn (một sprint, một đợt ra mắt, một quý), một team tập trung vào **một** metric phản ánh điểm nghẽn hiện tại. Khi đang làm onboarding, đó có thể là activation rate; sau khi đổi giá, đó là tỷ lệ chuyển từ dùng thử sang trả phí.

| | North Star | OMTM |
|---|---|---|
| Phạm vi | Toàn công ty | Một team |
| Vòng đời | Nhiều năm | Vài tuần đến một quý |
| Thay đổi khi | Mô hình kinh doanh thay đổi | Điểm nghẽn thay đổi |

OMTM thường là một trong các input metric của cây North Star.

## 4. Guardrail metric (counter metric)

Đẩy một con số lên có thể làm hỏng con số khác. **Guardrail metric** là metric không được xấu đi quá một ngưỡng đã thống nhất trong khi bạn tối ưu metric chính.

| Metric mục tiêu | Cách đạt mục tiêu đầy rủi ro | Guardrail |
|---|---|---|
| Số phiên mỗi người dùng | Gửi nhiều push notification hơn | Tỷ lệ gỡ app, tỷ lệ tắt thông báo |
| Số đơn hàng | Giảm giá sâu hơn | Biên lợi nhuận gộp mỗi đơn |
| Thời gian giao hàng | Tài xế chạy ẩu | Tỷ lệ giao đúng đơn, số sự cố an toàn |
| Thời gian xử lý ticket CS | Nhân viên đóng ticket sớm | Tỷ lệ ticket mở lại, CSAT |
| Tỷ lệ duyệt khoản vay | Nới lỏng thẩm định | Tỷ lệ nợ quá hạn 30 ngày |

Hãy hỏi: *"Đạt mục tiêu này thì có thể làm hỏng cái gì?"* rồi đo đúng cái đó. Viết guardrail kèm ngưỡng, ví dụ "tỷ lệ gỡ app không được vượt 1,2% mỗi tuần".

Guardrail đặc biệt quan trọng trong **A/B test**: một phiên bản thắng về conversion nhưng làm tăng tỷ lệ hoàn tiền thì chưa phải là thắng.

## 5. Phân cấp metric từ công ty đến team

| Cấp | Ví dụ | Review |
|---|---|---|
| Công ty | North Star + 3-5 KPI tài chính (doanh thu, biên lợi nhuận, dòng tiền) | Hằng tháng / hằng quý |
| Mảng sản phẩm | Input metric (activation, tần suất, success rate) | Hằng tuần |
| Team | OMTM + guardrail + metric vận hành | Hằng ngày / hằng tuần |

Mọi metric của team phải truy ngược lên được: nếu không giải thích được metric của team tác động thế nào tới một input metric, nhiều khả năng đó là vanity metric của team.

## 6. Phép thử cho North Star

Trước khi chọn một North Star, hãy hỏi:

- **Nó có thể tăng trong khi khách hàng bị thiệt không?** "Số lần mở app mỗi ngày" tăng nhờ thông báo gây phiền; "số phút xem" tăng nhờ autoplay dồn dập.
- **Trong dữ liệu của chính công ty, nó có dẫn dắt doanh thu không?** Kiểm tra tương quan qua các tháng trước, có tính độ trễ.
- **Team có tác động được trong một quý không?** Nếu không, nó sẽ không định hướng được công việc hằng ngày.
- **Nó có phải số đếm chỉ tăng không?** "Tổng số người đăng ký" là vanity metric, không phải North Star.

Một North Star có thể bị "làm đẹp" mà không tạo ra giá trị là North Star sai.

## 7. Sai lầm thường gặp

- Chọn doanh thu hoặc tổng số người dùng làm North Star.
- Có nhiều "North Star" (mỗi phòng ban một cái): đó là danh sách KPI, không phải North Star.
- Input metric không liên hệ gì với North Star.
- Tối ưu metric mà không có guardrail, một quý sau mới phát hiện thiệt hại.

## Ghi nhớ

- Một North Star thể hiện giá trị cho khách hàng và dẫn dắt doanh thu; doanh thu vẫn là KPI tài chính.
- Phân rã North Star thành input metric (breadth, depth, frequency, quality), mỗi input có owner.
- OMTM = metric trọng tâm cho điểm nghẽn hiện tại của team; đổi khi điểm nghẽn đổi.
- Mọi mục tiêu tăng trưởng cần guardrail có ngưỡng rõ ràng.
- Thử thách North Star: nó có thể tăng trong khi giá trị giảm không?
