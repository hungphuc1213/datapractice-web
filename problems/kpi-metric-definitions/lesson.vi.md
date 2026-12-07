# Định nghĩa metric chuẩn

Team Marketing báo conversion rate 3,1%; team Product báo 7,4% cho cùng một tuần. Cả hai câu query đều đúng: chúng chỉ đang tính hai thứ khác nhau dưới cùng một cái tên. Những cuộc tranh luận kiểu này tốn thời gian họp và làm mất niềm tin vào dữ liệu. Metric chỉ hữu ích khi mọi người tính nó theo cùng một cách, và điều đó đòi hỏi một định nghĩa bằng văn bản đủ chính xác để hai analyst viết ra cùng một câu SQL.

## 1. Cấu tạo của một định nghĩa metric

| Thành phần | Trả lời câu hỏi | Ví dụ: retention D7 |
|---|---|---|
| Tử số (numerator) | Đếm cái gì? | Người dùng hoạt động vào ngày thứ 7 sau khi cài app |
| Mẫu số (denominator) | Trên tổng thể nào? | Người dùng cài app trong ngày đó |
| Đơn vị phân tích (grain) | Đếm người dùng, phiên, đơn hàng hay thiết bị? | Người dùng |
| Khoảng thời gian | Chính xác là những ngày nào? | Chỉ ngày thứ 7 (không phải ngày 1-7) |
| Định nghĩa sự kiện | Thế nào là "hoạt động"? | Có ít nhất một phiên dài ≥ 10 giây |
| Bộ lọc / loại trừ | Loại bỏ những gì? | Tài khoản test, nhân viên, bot, cài lại app |
| Ngày quy kỳ (cohort / attribution date) | Dùng ngày nào để xếp một bản ghi vào kỳ? | Ngày cài app (không phải ngày hoạt động) |
| Đơn vị và làm tròn | Hiển thị thế nào? | %, 1 chữ số thập phân |

![Một định nghĩa metric đầy đủ](/lessons/kpi-metric-definitions/definition-card.svg)

Chỉ cần bỏ trống một dòng, hai analyst sẽ điền theo hai cách khác nhau.

## 2. Cùng tên, khác cách tính

### Conversion theo phiên và theo người dùng

Một người dùng truy cập 4 lần và mua 1 lần.

| Định nghĩa | Tử số | Mẫu số | Kết quả |
|---|---|---|---|
| Theo phiên | Số phiên có mua hàng = 1 | Số phiên = 4 | 25% |
| Theo người dùng | Số người đã mua = 1 | Số người dùng = 1 | 100% |

Conversion theo phiên trả lời "mỗi lượt truy cập hiệu quả đến đâu?"; conversion theo người dùng trả lời "rốt cuộc bao nhiêu người mua?". Cả hai đều hợp lệ; trộn chúng trong cùng một biểu đồ thì không.

### Retention D7: đúng ngày 7 và trong vòng 7 ngày

- **Đúng ngày (cách kinh điển)**: hoạt động vào chính ngày thứ 7. Chặt chẽ, phù hợp để so sánh các cohort.
- **Trong vòng 7 ngày (rolling)**: hoạt động ít nhất một lần trong ngày 1-7. Cao hơn nhiều và dễ cải thiện hơn.

Một team đổi từ cách này sang cách kia sẽ "tăng retention" từ 18% lên 41% chỉ sau một đêm mà không thay đổi gì.

### Success rate theo lần thử và theo yêu cầu

Một yêu cầu thanh toán thất bại hai lần, thành công ở lần thứ ba:

| Định nghĩa | Số thành công | Tổng | Tỷ lệ |
|---|---|---|---|
| Theo lần thử (attempt) | 1 | 3 | 33% |
| Theo yêu cầu (gộp các lần thử lại) | 1 | 1 | 100% |

Tỷ lệ theo lần thử phạt việc thử lại hai lần; tỷ lệ theo yêu cầu phản ánh trải nghiệm của khách hàng. Hãy chọn có chủ đích và ghi lại.

### "Người dùng hoạt động"

Mở app? Đăng nhập? Có giao dịch? Xem được một phút? Mỗi định nghĩa có thể chênh nhau 2-3 lần. Hãy chọn định nghĩa gần với **giá trị thật** nhất (một giao dịch, một bài học hoàn thành), chứ không phải sự kiện dễ ghi log nhất.

## 3. Quy tắc làm sạch là một phần của định nghĩa

Các quy tắc loại trừ thường làm KPI thay đổi vài điểm phần trăm:

| Quy tắc | Lý do |
|---|---|
| Loại tài khoản test và nội bộ | QA và nhân viên hành xử hoàn toàn khác khách hàng |
| Khử trùng lặp sự kiện | Sự kiện bị bắn hai lần làm số đếm phình ra |
| Gộp các lần thử lại thành một yêu cầu | Nếu không, một lần thất bại bị đếm nhiều lần |
| Xử lý hoàn tiền, chargeback, đơn hủy | Quyết định GMV là gộp (gross) hay thuần (net) |
| Loại bot / gian lận | Traffic ảo làm sai lệch conversion |
| Chọn múi giờ | Một ngày theo UTC và một ngày theo giờ Việt Nam (UTC+7) chia khác nhau |

```sql
-- Success rate theo yêu cầu, không tính tài khoản test và các lần thử lại
WITH requests AS (
  SELECT request_id,
         BOOL_OR(status = 'success') AS succeeded
  FROM payment_attempts
  WHERE NOT is_test
  GROUP BY request_id
)
SELECT ROUND(100.0 * COUNT(*) FILTER (WHERE succeeded) / NULLIF(COUNT(*), 0), 2) AS success_rate_pct
FROM requests;
```

## 4. Chọn đúng mẫu số

Mẫu số quyết định metric đang trả lời câu hỏi gì.

- **Churn**: số khách đang hoạt động **đầu kỳ**, không phải toàn bộ khách từng có.
- **Retention**: toàn bộ người dùng trong **cohort**, kể cả những người không quay lại (họ chính là điều cần đo).
- **Doanh thu trên mỗi khách hàng**: toàn bộ khách trong nhóm, kể cả khách chưa mua lần nào.
- **Tỷ lệ theo nhóm (segment)**: dùng mẫu số của chính nhóm đó, không phải tổng toàn công ty.

Thiếu dòng có giá trị 0 (người dùng không có hoạt động) sẽ âm thầm loại người khỏi mẫu số và làm mọi tỷ lệ đẹp hơn thực tế. Trong SQL, điều này thường có nghĩa là bắt đầu từ bảng tổng thể rồi `LEFT JOIN` dữ liệu hoạt động.

## 5. Kỳ báo cáo và ngày quy kỳ

- **Theo lịch hay cửa sổ trượt (rolling)**: "tháng 3" hay "30 ngày gần nhất". Cửa sổ trượt làm mượt biến động theo tuần nhưng các kỳ chồng lên nhau.
- **Dùng ngày nào**: đơn đặt ngày 31/3 và thanh toán ngày 1/4 thuộc tháng 3 nếu tính theo ngày đặt, tháng 4 nếu tính theo ngày thanh toán.
- **Chỉ so sánh kỳ đã trọn vẹn**: so một tháng đủ ngày với một tháng đang chạy dở luôn cho ra một mức "giảm" giả.
- **Dữ liệu về muộn**: hoàn tiền và chargeback về sau vài tuần, nên số liệu của các kỳ gần đây sẽ còn được điều chỉnh.

## 6. Metric dictionary (từ điển metric)

Một tài liệu (hoặc bảng) dùng chung, mỗi KPI một mục, là nguồn sự thật duy nhất:

| Trường | Ví dụ |
|---|---|
| Tên | Payment success rate (theo yêu cầu) |
| Ý nghĩa kinh doanh | Tỷ lệ yêu cầu thanh toán khách hoàn tất được, sau khi đã thử lại |
| Công thức | Số yêu cầu có ≥ 1 lần thử thành công / tổng số yêu cầu |
| Grain, kỳ, múi giờ | Yêu cầu; theo ngày; UTC+7 |
| Bộ lọc | Không tính tài khoản test và môi trường sandbox của merchant |
| Nguồn | `payment_attempts` (mỗi dòng là một lần thử) |
| Owner | Trưởng bộ phận Payments |
| Target / ngưỡng | ≥ 98,5% xanh, < 97,5% đỏ |
| Lưu ý | Trước 03/2026, các lần thử lại trên Android bị ghi như yêu cầu mới |
| Phiên bản / ngày thay đổi | v2, 01/04/2026 (gộp các lần thử lại) |

Khi định nghĩa thay đổi, hãy đánh phiên bản mới, tính lại dữ liệu lịch sử nếu được, và ghi chú trên dashboard để bước nhảy do đổi định nghĩa không bị hiểu nhầm là thay đổi thật.

## 7. Sai lầm thường gặp

- Hai team dùng cùng tên metric nhưng khác công thức.
- Bỏ người dùng không có hoạt động khỏi mẫu số.
- So sánh kỳ hiện tại chưa trọn vẹn với kỳ trước đã trọn vẹn.
- Âm thầm đổi định nghĩa rồi báo cáo bước nhảy như thành tích.
- Định nghĩa theo sự tiện ghi log ("hoạt động = mở app") thay vì phản ánh giá trị.

## Ghi nhớ

- Ghi rõ tử số, mẫu số, grain, khoảng thời gian, định nghĩa sự kiện, bộ lọc, ngày quy kỳ và đơn vị.
- Gắn nhãn rõ các định nghĩa thay thế (theo phiên hay theo người dùng, đúng ngày hay rolling) thay vì âm thầm chọn một.
- Quy tắc loại trừ (test, trùng lặp, thử lại, hoàn tiền, múi giờ) là một phần của metric.
- Mẫu số quyết định câu hỏi; giữ lại các dòng có giá trị 0.
- Duy trì metric dictionary có đánh phiên bản làm nguồn sự thật duy nhất.
