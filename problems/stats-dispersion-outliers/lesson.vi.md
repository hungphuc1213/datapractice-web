# Độ phân tán & outlier

Hai cửa hàng có thể cùng trung bình 5.000 USD mỗi ngày: một cửa hàng ngày nào cũng 4.900–5.100, cửa hàng kia dao động từ 1.000 đến 9.000. Giá trị trung bình che mất sự khác biệt đó. Các thước đo **độ phân tán** mô tả được nó, và là nền tảng để phát hiện outlier.

## 1. Range

Range = max − min. Dễ giải thích nhưng chỉ phụ thuộc vào hai giá trị, nên một giá trị cực đoan là đủ làm nó thay đổi hoàn toàn.

## 2. Phương sai và độ lệch chuẩn

**Phương sai** là trung bình bình phương khoảng cách đến mean; **độ lệch chuẩn (SD)** là căn bậc hai của phương sai, quay về đúng đơn vị gốc.

![Cùng mean, độ lệch chuẩn khác nhau](/lessons/stats-dispersion-outliers/sd-compare.svg)

s² = Σ(x − x̄)² / (n − 1)   s = √s²

- Với **mẫu**, chia cho **n − 1** (SD mẫu). Với toàn bộ tổng thể, chia cho n.
- `Series.std()` của pandas mặc định chia cho n − 1; `np.std()` chia cho n. Dùng lẫn hai cái là lỗi kinh điển.

```python
df["revenue"].std()          # SD mẫu (n - 1)
df["revenue"].std(ddof=0)    # SD tổng thể (n)
```

## 3. Hệ số biến thiên

SD có cùng đơn vị với dữ liệu, nên cửa hàng lớn gần như luôn có SD lớn hơn. **Hệ số biến thiên** so độ phân tán tương đối với mean:

CV = SD / mean × 100%

Cửa hàng có mean 1.000 và SD 200 (CV 20%) kém ổn định hơn cửa hàng có mean 5.000 và SD 600 (CV 12%), dù SD của nó nhỏ hơn. Chỉ dùng CV cho giá trị dương có mốc 0 thật (doanh thu, thời gian), không dùng cho nhiệt độ hay điểm số có thể âm.

## 4. Tứ phân vị và IQR

Tứ phân vị chia dữ liệu đã sắp thành bốn phần: **Q1** (percentile 25), **Q2** (median) và **Q3** (percentile 75). **Khoảng tứ phân vị** IQR = Q3 − Q1 bao 50% dữ liệu ở giữa và, giống median, ít bị outlier ảnh hưởng.

![Box plot: tứ phân vị, IQR và hàng rào Tukey](/lessons/stats-dispersion-outliers/boxplot-iqr.svg)

```python
q1, q3 = df["minutes"].quantile([0.25, 0.75])
iqr = q3 - q1
```

Mỗi công cụ nội suy tứ phân vị hơi khác nhau (pandas mặc định nội suy tuyến tính); hãy ghi rõ phương pháp khi kết quả cần khớp nhau.

**Box plot** vẽ đúng những con số này: hộp đi từ Q1 đến Q3, vạch trong hộp là median, râu kéo đến điểm xa nhất còn nằm trong hàng rào, các chấm bên ngoài là outlier.

## 5. Quy tắc xác định outlier

| Quy tắc | Là outlier nếu | Phù hợp với |
|---|---|---|
| **Hàng rào IQR (Tukey)** | x < Q1 − 1.5 × IQR hoặc x > Q3 + 1.5 × IQR | Mọi hình dạng, dữ liệu lệch |
| **z-score** | \|z\| > 3 (hoặc 2.5 với mẫu nhỏ), với z = (x − mean) / SD | Dữ liệu gần đối xứng, hình chuông |

z-score cho biết một giá trị cách mean bao nhiêu SD. Vì chính mean và SD cũng bị outlier kéo lệch, quy tắc IQR thường an toàn hơn với dữ liệu kinh doanh bị lệch.

## 6. Outlier thật hay lỗi dữ liệu?

Outlier là một câu hỏi, không phải phán quyết:

- **Lỗi dữ liệu**: năm sinh 1890, giá bị gõ thừa ba số 0, số lượng âm. Sửa hoặc loại bỏ và ghi rõ việc đã sửa.
- **Thật nhưng khác biệt**: một đơn B2B lớn gấp 500 lần bình thường, lưu lượng ngày Black Friday. Giữ lại, nhưng phân tích riêng hoặc dùng thước đo vững (median, IQR).
- **Chính là tín hiệu cần tìm**: thanh toán thất bại tăng đột biến. Đây đúng là điều bạn được yêu cầu phát hiện.

## Ghi nhớ

- SD đo khoảng cách điển hình đến mean; dùng SD mẫu (n − 1) cho mẫu.
- So độ phân tán giữa các nhóm khác quy mô bằng CV.
- Hàng rào IQR vững với outlier; z-score giả định dữ liệu gần đối xứng.
- Điều tra outlier trước khi loại bỏ.
