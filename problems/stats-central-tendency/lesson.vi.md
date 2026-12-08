# Xu hướng trung tâm

"Một ngày điển hình trông như thế nào?" là câu hỏi đầu tiên đằng sau phần lớn báo cáo. Thống kê có nhiều cách trả lời, và chọn sai thước đo là một trong những lỗi phổ biến nhất khi làm báo cáo kinh doanh.

## 0. Ôn nhanh pandas cho khóa này

Mọi bài tập Statistics đều là một hàm pandas `solve()`. Bạn cần bốn thao tác từ khóa Python for Data Analysis (chủ đề 1-3); nếu thao tác nào còn lạ, hãy học các chủ đề đó trước.

```python
df["cups"].mean()                                    # một con số cho cả cột
df[df["store"] == "A"]                               # giữ lại một số dòng (boolean mask)
df["revenue"] = df["orders"] * df["aov"]             # tạo cột mới, tính theo từng dòng
df.groupby("store", as_index=False)["cups"].agg(     # mỗi cửa hàng một dòng
    mean_cups="mean", median_cups="median"
)
```

`groupby(...).agg(ten_cot="ham")` trả về mỗi nhóm một dòng với tên cột gọn; `lambda s: ...` trong `agg` chạy hàm của riêng bạn trên giá trị của từng nhóm (ví dụ `lambda s: s.mode().min()`).

## 1. Mean

**Mean** (trung bình cộng) là tổng chia cho số lượng: x̄ = Σx / n.

```python
df["cups"].mean()
```

Mean dùng mọi giá trị, đó vừa là điểm mạnh vừa là điểm yếu: chỉ một giá trị cực đoan cũng kéo mean đi rất xa. Bảy mức lương 9, 10, 10, 11, 12, 13 và 85 triệu đồng có mean 21,4 triệu, một con số không mô tả đúng ai trong team.

## 2. Median

**Median** (trung vị) là giá trị ở giữa sau khi sắp xếp. Nếu số phần tử chẵn thì median là trung bình của hai giá trị ở giữa.

```python
df["cups"].median()      # 9, 10, 12, 20 -> (10 + 12) / 2 = 11
```

Median không quan tâm các giá trị cực đoan xa đến đâu, nên nó **ít bị ảnh hưởng bởi outlier**. Ví dụ lương ở trên có median 11 triệu, mô tả mức lương điển hình tốt hơn nhiều.

## 3. Mode

**Mode** là giá trị xuất hiện nhiều nhất. Đây là thước đo duy nhất dùng được cho dữ liệu phân loại (phương thức thanh toán phổ biến nhất) và phù hợp với thang rời rạc như đánh giá 1–5 sao.

```python
df["cups"].mode()        # mọi giá trị phổ biến nhất, đã sắp; .mode().min() giữ giá trị nhỏ nhất
```

Một cột có thể có nhiều mode; hãy quyết định trước cách xử lý khi bằng nhau.

## 4. Mean, median và độ lệch

| Hình dạng dữ liệu | Quan hệ | Ví dụ |
|---|---|---|
| Đối xứng | mean ≈ median | Chiều cao, số ly mỗi ngày của một cửa hàng ổn định |
| Lệch phải (đuôi dài về phía giá trị lớn) | mean > median | Thu nhập, giá trị đơn, thời gian giao |
| Lệch trái (đuôi dài về phía giá trị nhỏ) | mean < median | Điểm của một bài thi dễ |

![Với dữ liệu lệch phải, mean bị kéo lên cao hơn median](/lessons/stats-central-tendency/skew-mean-median-mode.svg)

Mean và median chênh nhau nhiều là một tín hiệu: hãy xem phân phối trước khi báo cáo một con số duy nhất.

## 5. Trung bình có trọng số

Khi các nhóm có quy mô khác nhau, lấy trung bình cộng của các giá trị trung bình là sai. **Trung bình có trọng số** gán cho mỗi giá trị một trọng số:

![Trung bình có trọng số và trung bình của trung bình](/lessons/stats-central-tendency/weighted-average.svg)

x̄_w = Σ(wᵢ × xᵢ) / Σwᵢ

Ví dụ: App có 100 đơn với AOV 200 nghìn, Web có 400 đơn với AOV 300 nghìn. Trung bình của hai AOV là 250 nghìn, nhưng AOV thật là (100 × 200 + 400 × 300) / 500 = **280 nghìn**. Bẫy "trung bình của trung bình" xuất hiện mỗi khi bạn lấy trung bình các tỷ lệ hoặc giá trị trung bình được tính trên các nhóm có quy mô khác nhau.

```python
(df["orders"] * df["aov"]).sum() / df["orders"].sum()
```

## 6. Trimmed mean

**Trimmed mean** bỏ đi một tỷ lệ cố định các giá trị nhỏ nhất và lớn nhất (ví dụ 10% mỗi đầu) rồi mới lấy trung bình. Nó nằm giữa mean và median: vẫn dùng phần lớn dữ liệu nhưng ít nhạy với outlier hơn.

```python
s = df["amount"].sort_values()
k = int(len(s) * 0.1)
s.iloc[k : len(s) - k].mean()
```

## Chọn thước đo phù hợp

| Tình huống | Dùng |
|---|---|
| Số liệu đối xứng, không có giá trị cực đoan | Mean |
| Số liệu lệch hoặc có outlier (thu nhập, giá trị đơn, thời gian) | Median |
| Dữ liệu phân loại hoặc giá trị phổ biến nhất | Mode |
| Lấy trung bình của trung bình nhóm hoặc của các tỷ lệ | Trung bình có trọng số |

## Ghi nhớ

- Mean dùng mọi giá trị nên bị outlier kéo lệch; median thì vững hơn.
- Mean > median thường nghĩa là phân phối lệch phải.
- Không bao giờ lấy trung bình của trung bình các nhóm có quy mô khác nhau: hãy dùng trọng số.
