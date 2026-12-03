# Xác suất cơ bản

Xác suất là ngôn ngữ của sự không chắc chắn: khả năng khách mua lại, khả năng một giao dịch thất bại, khả năng một cảnh báo là gian lận thật. Analyst chủ yếu ước lượng xác suất từ dữ liệu dưới dạng **số đếm / tổng**, nên kỹ năng quan trọng nhất là chọn đúng cái tổng.

## 1. Biến cố và không gian mẫu

- **Không gian mẫu** là tập mọi kết quả có thể xảy ra (mọi khách hàng, mọi phiên truy cập).
- **Biến cố** là một tập con của nó ("khách đặt hàng từ hai lần trở lên").
- P(A) = số kết quả thuộc A / tổng số kết quả, nằm trong khoảng 0 đến 1.
- **Biến cố bù**: P(không A) = 1 − P(A).

Chọn không gian mẫu là một nửa công việc. "Tỷ lệ mua lại" chia cho số **đơn hàng** thay vì số **khách hàng** là trả lời một câu hỏi khác.

## 2. Quy tắc cộng

P(A hoặc B) = P(A) + P(B) − P(A và B)

![Quy tắc cộng trên biểu đồ Venn](/lessons/stats-probability/venn-addition.svg)

Trừ phần giao để không bị đếm hai lần. Nếu tháng này 30% người dùng trả bằng thẻ, 50% bằng ví điện tử và 10% dùng cả hai, thì 30 + 50 − 10 = 70% dùng ít nhất một trong hai. Với các biến cố không thể cùng xảy ra (**xung khắc**), phần giao bằng 0.

## 3. Xác suất có điều kiện

P(A | B) là xác suất của A **trong số các trường hợp B đã xảy ra**:

P(A | B) = P(A và B) / P(B)

Từ bảng các phiên truy cập:

| | Có mua | Không mua | Tổng |
|---|---|---|---|
| Thấy khuyến mãi | 10 | 40 | 50 |
| Không thấy | 9 | 141 | 150 |
| Tổng | 19 | 181 | 200 |

- P(mua | khuyến mãi) = 10 / 50 = 0,20 (chia cho tổng **dòng**).
- P(khuyến mãi | mua) = 10 / 19 ≈ 0,53 (chia cho tổng **cột**).

Hai con số này trả lời hai câu hỏi khác nhau và thường bị nhầm. "53% người mua đã thấy khuyến mãi" không có nghĩa là khuyến mãi làm 53% người xem mua hàng.

```python
df.groupby("saw_promo")["purchased"].mean()      # P(mua | nhóm)
pd.crosstab(df["saw_promo"], df["purchased"], normalize="index")
```

## 4. Độc lập và quy tắc nhân

A và B **độc lập** khi biết một biến cố không làm thay đổi xác suất của biến cố kia: P(A | B) = P(A), tương đương P(A và B) = P(A) × P(B).

Ví dụ: P(mua cà phê) = 0,3, P(ghé buổi sáng) = 0,5, P(cả hai) = 0,15 = 0,3 × 0,5, nên trong dữ liệu này việc mua cà phê độc lập với thời điểm trong ngày. Nếu P(cả hai) là 0,25 thì khách buổi sáng mua cà phê nhiều hơn.

## 5. Định lý Bayes

Định lý Bayes đổi P(B | A) thành P(A | B):

![Định lý Bayes bằng tần suất tự nhiên](/lessons/stats-probability/bayes-tree.svg)

P(A | B) = P(B | A) × P(A) / P(B)

Một mô hình gian lận bắt được 95% vụ gian lận và cảnh báo nhầm 5% giao dịch bình thường; 1% giao dịch là gian lận. Trong các giao dịch bị cảnh báo, bao nhiêu phần trăm là gian lận thật?

- Gian lận thật bị cảnh báo: 1% × 95% = 0,95% tổng giao dịch.
- Giao dịch bình thường bị cảnh báo: 99% × 5% = 4,95%.
- P(gian lận | bị cảnh báo) = 0,95 / (0,95 + 4,95) ≈ **16%**.

Khi biến cố hiếm (**tỷ lệ nền** thấp), phần lớn cảnh báo là sai kể cả với mô hình chính xác. Bỏ qua tỷ lệ nền là lỗi suy luận phổ biến.

## 6. Những ngộ nhận thường gặp

- **Gambler's fallacy**: "đã thất bại năm lần liền, lần sau chắc chắn thành công". Các biến cố độc lập không có trí nhớ.
- **Bỏ qua tỷ lệ nền (base rate neglect)**: đánh giá P(A | B) chỉ từ P(B | A), như ví dụ gian lận.
- **Nhầm P(A | B) với P(B | A)**: "phần lớn người mua đã xem quảng cáo" không phải là "quảng cáo làm phần lớn người xem mua hàng".

## Ghi nhớ

- Xác suất từ dữ liệu = số đếm của biến cố / số đếm của đúng không gian mẫu.
- P(A | B) chia cho tổng của B; hãy kiểm tra câu hỏi đang nói về tổng nào.
- Với biến cố hiếm: luôn kết hợp độ chính xác của phép kiểm tra với tỷ lệ nền (Bayes).
