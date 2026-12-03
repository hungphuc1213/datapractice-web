# Phân phối

Mean và SD tóm tắt một cột bằng hai con số. **Phân phối** cho thấy toàn cảnh: giá trị tập trung ở đâu, trải rộng đến mức nào và có phía nào có đuôi dài không. Hãy xem phân phối trước khi chọn bất kỳ thống kê nào.

## 1. Histogram và bin

Histogram đếm số giá trị rơi vào mỗi khoảng (**bin**). Bảng tần suất phía sau rất dễ dựng bằng pandas:

```python
labels = ["0-99", "100-199", "200-299", "300+"]
band = pd.cut(df["price"], bins=[0, 100, 200, 300, np.inf], right=False, labels=labels)
band.value_counts().reindex(labels, fill_value=0)
```

- `right=False` làm mỗi bin chứa cận dưới: 100 thuộc `100-199`. Với mặc định `right=True`, 100 sẽ rơi vào bin bên dưới.
- Giữ cả bin rỗng (đếm 0): một khoảng trống trong phân phối cũng là thông tin.
- Độ rộng bin thay đổi bức tranh. Quá rộng thì che mất hình dạng, quá hẹp thì chỉ thấy nhiễu. Hãy thử vài độ rộng.

## 2. Hình dạng: đối xứng và lệch

| Hình dạng | Trông thấy gì | Dữ liệu kinh doanh điển hình |
|---|---|---|
| Đối xứng, hình chuông | Một đỉnh ở giữa | Sai số đo lường, sản lượng hằng ngày của cửa hàng ổn định |
| **Lệch phải** | Đuôi dài bên phải, mean > median | Thu nhập, giá trị đơn, thời gian giao, độ dài phiên |
| **Lệch trái** | Đuôi dài bên trái, mean < median | Điểm bài kiểm tra dễ, tuổi nghỉ hưu |
| Hai đỉnh (bimodal) | Hai nhóm trộn vào nhau | Đơn ngày thường và cuối tuần, hai phân khúc khách hàng |

![Phân phối đối xứng, lệch phải và lệch trái](/lessons/stats-distributions/shapes.svg)

Histogram hai đỉnh thường là dấu hiệu bạn nên tách dữ liệu ra trước khi tóm tắt.

## 3. Phân phối chuẩn

Phân phối **chuẩn** (Gaussian) là đường cong hình chuông đối xứng, mô tả bởi mean μ và SD σ. Nhiều đại lượng có phân phối gần chuẩn, và trung bình của các mẫu lớn có phân phối chuẩn ngay cả khi dữ liệu gốc không chuẩn (định lý giới hạn trung tâm, ở các topic sau).

![Quy tắc 68-95-99,7 của phân phối chuẩn](/lessons/stats-distributions/normal-68-95-997.svg)

**Quy tắc 68–95–99.7** với dữ liệu chuẩn:

| Khoảng | Tỷ lệ giá trị |
|---|---|
| μ ± 1σ | khoảng 68% |
| μ ± 2σ | khoảng 95% |
| μ ± 3σ | khoảng 99,7% |

Ví dụ: thời gian giao gần chuẩn với mean 30 và SD 5 phút. Khoảng 95% đơn mất 20–40 phút, nên chỉ khoảng 2,5% đơn mất hơn 40 phút. Quy tắc này chỉ đúng với dữ liệu gần chuẩn; với thời gian giao lệch phải, số đơn vượt mean + 2σ có thể nhiều hơn 2,5% rất nhiều.

## 4. Percentile

**Percentile thứ p** là giá trị mà p% dữ liệu nằm dưới nó. P50 là median; P90 = 45 phút nghĩa là 90% đơn được giao trong vòng 45 phút.

```python
df["minutes"].quantile([0.5, 0.9, 0.99])
```

- Percentile mô tả trung thực dữ liệu lệch, vì vậy mục tiêu chất lượng dịch vụ được viết là "P90 dưới 45 phút" chứ không phải trung bình.
- Đừng nhầm **percentile** (một giá trị) với **phần trăm** (một tỷ lệ).
- Percentile cao (P99) cần nhiều quan sát mới ổn định; với 30 đơn, P99 gần như chính là giá trị lớn nhất.

## Ghi nhớ

- Luôn xem phân phối (histogram hoặc percentile) trước khi tóm tắt.
- Dữ liệu kinh doanh lệch phải: ưu tiên median và percentile hơn mean.
- Quy tắc 68–95–99.7 chỉ áp dụng cho dữ liệu gần chuẩn.
- Với bin: quyết định cận nào được tính vào, và giữ cả bin rỗng.
