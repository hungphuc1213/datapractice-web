# Kiểm định giả thuyết

AOV của cửa hàng A là 254 nghìn, của cửa hàng B là 244 nghìn. A tốt hơn thật, hay khoảng chênh chỉ là nhiễu do lấy mẫu? **Kiểm định giả thuyết** trả lời câu hỏi đó một cách có kỷ luật.

## 1. Giả thuyết không và giả thuyết đối

- **H0 (giả thuyết không)**: không có tác động, không có khác biệt. "mean_A = mean_B", "trang thanh toán mới không làm thay đổi tỷ lệ chuyển đổi".
- **H1 (giả thuyết đối)**: tác động bạn muốn phát hiện. "mean_A ≠ mean_B" (hai phía) hoặc "tỷ lệ chuyển đổi mới > cũ" (một phía).

Hãy viết H0 và H1 **trước khi** xem kết quả, dưới dạng phát biểu về tổng thể, với một chỉ số đo được.

## 2. p-value và mức ý nghĩa

**p-value** là xác suất thấy được khoảng chênh ít nhất lớn như đã quan sát **nếu H0 đúng**.

![p-value và miền bác bỏ](/lessons/stats-hypothesis-testing/p-value.svg)

- p-value nhỏ → dữ liệu này sẽ rất bất ngờ nếu H0 đúng → bác bỏ H0.
- **Mức ý nghĩa α** (thường là 0,05) là ngưỡng chọn trước: bác bỏ H0 khi p < α.

p-value **không phải** là:

- xác suất H0 đúng;
- độ lớn hay tầm quan trọng của tác động: với mẫu rất lớn, một chênh lệch nhỏ vô nghĩa cũng thành "có ý nghĩa thống kê";
- p = 0,06 không có nghĩa là "không có tác động"; nó nghĩa là bằng chứng chưa đủ mạnh ở mức α = 0,05.

## 3. Sai lầm loại I và loại II

| | H0 thật sự đúng | H0 thật sự sai |
|---|---|---|
| Bác bỏ H0 | **Sai lầm loại I** (dương tính giả), xác suất α | Đúng |
| Giữ H0 | Đúng | **Sai lầm loại II** (âm tính giả), xác suất β |

![Sai lầm loại I và loại II](/lessons/stats-hypothesis-testing/type-i-ii.svg)

- Loại I: tung ra một tính năng không có tác dụng gì.
- Loại II: bỏ lỡ một cải tiến thật, thường vì mẫu quá nhỏ.
- **Power (độ mạnh)** = 1 − β, khả năng phát hiện một tác động thật có độ lớn cho trước. Mẫu càng lớn, power càng cao.

## 4. t-test: so sánh hai mean

Với hai nhóm độc lập, **Welch t-test** không giả định phương sai bằng nhau:

t = (x̄_A − x̄_B) / √(s²_A / n_A + s²_B / n_B)

với bậc tự do theo công thức Welch. Với mẫu lớn, |t| > 1.96 tương ứng gần đúng với p < 0,05 (hai phía).

```python
a = df.loc[df["store"] == "A", "amount"]
b = df.loc[df["store"] == "B", "amount"]
t = (a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b))
```

## 5. Kiểm định chi-square: hai biến phân loại có liên quan không?

Dùng **kiểm định chi-square về tính độc lập** cho hai biến phân loại (kênh × phương thức thanh toán). So số đếm quan sát O với số đếm kỳ vọng nếu hai biến độc lập: E = tổng dòng × tổng cột / tổng chung.

χ² = Σ (O − E)² / E

Ví dụ: người dùng App trả bằng thẻ 30 và ví 70; người dùng Web trả bằng thẻ 60 và ví 40. Số kỳ vọng mỗi dòng là 45 / 55, nên χ² = 2 × 15²/45 + 2 × 15²/55 ≈ **18,2**. Với 1 bậc tự do, giá trị tới hạn ở mức 5% là 3,84, nên kênh và phương thức thanh toán có liên quan với nhau.

## 6. Từ kết quả kiểm định đến kết luận kinh doanh

1. Nêu H0 / H1 và α trước khi kiểm định.
2. Chạy kiểm định, báo cáo độ lớn tác động **và** độ bất định (chênh lệch, khoảng tin cậy, p-value).
3. Diễn giải: "AOV của B cao hơn 10 nghìn, nhưng khác biệt chưa có ý nghĩa thống kê (p = 0,39); nên thu thập thêm hai tuần trước khi quyết định".

## Ghi nhớ

- H0 là "không khác biệt"; p-value nhỏ là bằng chứng chống lại H0, không chứng minh tác động lớn.
- Loại I = báo động nhầm (α), loại II = bỏ lỡ tác động (β); cỡ mẫu quyết định power.
- t-test so sánh mean; chi-square kiểm tra hai biến phân loại có liên quan không.
