# Lập luận, bias & ngụy biện

Mọi insight bạn trình bày đều là một lập luận. Hiểu lập luận được xây dựng — và đổ vỡ — như thế nào giúp bạn bảo vệ lập luận của mình và nhanh chóng phát hiện lập luận yếu.

## 1. Cấu trúc của lập luận: Claim – Evidence – Reasoning

- **Claim (luận điểm)**: điều bạn khẳng định. "Checkout mới làm tăng conversion."
- **Evidence (bằng chứng)**: dữ liệu. "Conversion tăng từ 2,1% lên 2,6% trong hai tuần sau khi ra mắt."
- **Reasoning (lập luận)**: vì sao bằng chứng ủng hộ luận điểm. "Cơ cấu traffic và chiến dịch không đổi trong giai đoạn đó, và nhóm A/B test cho thấy mức tăng tương tự."

![Claim, evidence, reasoning](/lessons/ct-arguments-bias/claim-evidence-reasoning.svg)

Lập luận có claim mà không có bằng chứng chỉ là ý kiến. Có bằng chứng mà thiếu reasoning thì người đọc phải tự đoán mối liên hệ — và có thể đoán sai.

## 2. Các cognitive bias analyst hay mắc

| Bias | Điều gì xảy ra | Ví dụ | Cách khắc phục |
|---|---|---|---|
| **Confirmation bias** | Chỉ tìm dữ liệu xác nhận điều mình tin | Chỉ xem các chỉ số cho thấy chiến dịch hiệu quả | Viết ra kết quả nào sẽ chứng minh mình sai, rồi đi tìm nó |
| **Survivorship bias** | Chỉ phân tích những đối tượng "sống sót" | Nghiên cứu đặc điểm khách trung thành hiện tại, bỏ qua những người đã rời bỏ | Đưa cả nhóm đã rời đi vào dữ liệu |
| **Anchoring bias** | Phụ thuộc quá mức vào con số nghe đầu tiên | Dự báo tăng 20% vì năm ngoái tăng 20% | Xây ước lượng từ các driver trước khi nhìn vào con số neo |
| **Selection bias** | Mẫu không đại diện | Khảo sát chỉ gửi người dùng app nhưng dùng để kết luận cho mọi khách hàng | Kiểm tra cách chọn mẫu; so hồ sơ mẫu với tổng thể |

## 3. Các ngụy biện logic thường gặp

- **Tương quan ≠ nhân quả**: doanh số kem và số vụ đuối nước cùng tăng vì cả hai đều tăng vào mùa hè. Hãy tìm yếu tố thứ ba và xem chiều của quan hệ nhân quả.
- **Post hoc**: "Doanh thu giảm sau khi đổi giao diện, vậy giao diện mới là nguyên nhân" — có thể có thứ khác thay đổi cùng lúc (mùa vụ, giá, đối thủ).
- **Khái quát vội vàng**: kết luận từ quá ít trường hợp ("ba khách phàn nàn, vậy ai cũng ghét").
- **Song đề giả (false dilemma)**: "Hoặc giảm giá, hoặc mất thị trường" — bỏ qua các lựa chọn khác.
- **Viện dẫn thẩm quyền**: "CEO nghĩ vậy" không phải là bằng chứng.
- **Cherry-picking**: chọn khoảng thời gian khiến xu hướng trông như mình muốn.

## 4. Kiểm tra quan hệ nhân quả

Trước khi khẳng định X gây ra Y, hãy hỏi:

1. X có xảy ra **trước** Y không?
2. Có **cơ chế** hợp lý nào không?
3. Có **yếu tố thứ ba** nào giải thích cả hai không?
4. Hiệu ứng có giữ nguyên trong **nhóm đối chứng** (A/B test, vùng khác, các năm trước) không?

## Ghi nhớ

- Một lập luận = claim + evidence + reasoning.
- Gọi tên bias của mình: confirmation, survivorship, anchoring, selection.
- Tương quan là manh mối, không phải bằng chứng; kiểm tra thời điểm, cơ chế, yếu tố gây nhiễu và nhóm đối chứng.
