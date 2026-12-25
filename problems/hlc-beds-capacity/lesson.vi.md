# Giường bệnh và số ngày nằm viện

Mỗi tối, điều dưỡng trưởng khoa Nội lại gọi khắp bệnh viện để xin một chiếc giường trống. Báo cáo tháng ghi công suất giường 92%, nghĩa là vẫn còn 8% trống. Cả hai đều đúng, và bài này giải thích vì sao.

Bạn sẽ học cách đếm số bệnh nhân lúc nửa đêm, tính công suất giường khi bệnh nhân nằm vắt qua hai tháng, đọc số ngày nằm viện, và tính xem một khoa cần bao nhiêu giường.

## Đếm bệnh nhân lúc nửa đêm

Bệnh viện đếm số người đang nằm viện vào lúc nửa đêm, gọi là **midnight census**. Mỗi người nằm qua một đêm được tính là một **ngày giường** (patient day).

```formula
Số ngày giường = tổng midnight census của mọi đêm trong kỳ
```

Quy ước thường dùng là tính ngày nhập viện và không tính ngày xuất viện. Người vào ngày 10 và ra ngày 14 đã nằm bốn đêm, nên là bốn ngày giường.

Phần khó nằm ở những bệnh nhân nằm vắt qua hai tháng. Muốn tính tháng 6, bạn chỉ lấy phần nằm trong tháng 6.

![Chỉ tính phần nằm viện trong tháng 6](/lessons/hlc-beds-capacity/clip.vi.svg)

| Bệnh nhân | Vào | Ra | Số đêm trong tháng 6 |
|---|---|---|---|
| A | 28/5 | 3/6 | 2 |
| B | 10/6 | 14/6 | 4 |
| C | 27/6 | 5/7 | 4 |

Nếu chỉ lọc những người nhập viện trong tháng 6, bạn mất bệnh nhân A. Nếu cộng nguyên cả đợt nằm viện, bạn tính nhầm bốn đêm của tháng 5 và bốn đêm của tháng 7. Trong SQL, bạn cắt hai đầu bằng `GREATEST` và `LEAST`. Bệnh nhân chưa xuất viện có ngày ra để trống, nên hãy coi như họ còn nằm hết tháng.

```sql
SELECT SUM(LEAST(COALESCE(discharged_on, DATE '2026-07-01'), DATE '2026-07-01')
         - GREATEST(admitted_on, DATE '2026-06-01')) AS patient_days
FROM stays
WHERE admitted_on < DATE '2026-07-01'
  AND (discharged_on IS NULL OR discharged_on > DATE '2026-06-01');
```

## Công suất giường

```formula
Công suất giường = số ngày giường đã dùng ÷ (số giường × số ngày trong kỳ)
```

Một khoa có 20 giường và 510 ngày giường trong tháng 6. Công suất là 510 / 600 = 85%, trung bình mỗi đêm có 17 bệnh nhân.

Nghe thì 100% có vẻ là hiệu quả nhất. Thực tế bệnh nhân không đến đều đặn, và một khoa kín hoàn toàn thì không nhận được ca cấp cứu nào.

![Thời gian chờ giường tăng nhanh khi khoa gần đầy](/lessons/hlc-beds-capacity/occupancy.vi.svg)

Hình trên lấy từ một mô hình hàng đợi đơn giản. Tăng công suất từ 80% lên 85% thì thời gian chờ tăng khoảng 1,4 lần. Tăng từ 90% lên 95% thì thời gian chờ tăng hơn gấp đôi. Con số cụ thể ở mỗi bệnh viện sẽ khác, nhưng hình dạng đường cong thì giống nhau. Vì vậy nhiều nơi lập kế hoạch ở mức khoảng 85%.

Con số trung bình của tháng cũng che đi nhiều thứ. Công suất 92% có thể gồm những ngày cuối tuần 80% và những ngày giữa tuần 100%. Đó là lý do điều dưỡng trưởng phải gọi điện mỗi tối. Hãy xem census theo từng ngày và báo cáo thêm số ngày vượt 95%.

## Số ngày nằm viện trung bình

**ALOS** (average length of stay) là số ngày nằm viện trung bình của những bệnh nhân đã xuất viện.

Giả sử chín bệnh nhân nằm 4 ngày và một bệnh nhân nằm 44 ngày. Trung bình là 80 / 10 = 8 ngày, gấp đôi trải nghiệm của hầu hết mọi người. Trung vị vẫn là 4. Nếu ALOS tăng, hãy xem trung vị trước. Trung vị không đổi nghĩa là vài ca kéo dài đang gây ra sự thay đổi, và bạn nên xem riêng từng ca đó.

Khi so sánh, chỉ so những bệnh nhân có cùng lý do nằm viện. Khoa có nhiều ca thay khớp háng sẽ luôn có ALOS cao hơn khoa mổ ruột thừa.

## Khoa này cần bao nhiêu giường?

```formula
Số bệnh nhân trung bình mỗi đêm = số ca nhập viện mỗi ngày × ALOS
Số giường cần = số bệnh nhân trung bình ÷ công suất mục tiêu, làm tròn lên
```

Mỗi ngày có 5 ca nhập viện và mỗi người nằm 4 ngày, vậy trung bình có 20 bệnh nhân. Với công suất mục tiêu 85%, khoa cần 20 / 0,85 = 23,5, tức 24 giường.

Nếu ALOS giảm nửa ngày, còn 17,5 bệnh nhân và 21 giường là đủ. Rút ngắn nửa ngày tương đương với có thêm ba giường mà không phải xây gì cả. Nhưng quyết định này thuộc về bác sĩ. Khi ALOS giảm, bạn theo dõi luôn tỷ lệ tái nhập viện, vì cho về quá sớm chỉ chuyển vấn đề sang chỗ khác.

## Đủ khỏe để về mà vẫn nằm viện

Cách an toàn nhất để rút ngắn thời gian là tìm những ngày mà bệnh nhân không còn cần nằm viện nữa.

| Lý do chậm xuất viện | Số bệnh nhân | Số ngày giường |
|---|---|---|
| Chờ giấy tờ | 22 | 30 |
| Chờ chỗ ở cơ sở chăm sóc | 5 | 45 |
| Chờ xe đưa về | 9 | 10 |

Chờ giấy tờ là lý do hay gặp nhất, nhưng chờ chỗ ở cơ sở chăm sóc mới chiếm nhiều ngày giường nhất. Tổng cộng 85 ngày, chia cho 30 ngày của tháng, tương đương gần ba giường bị chiếm mỗi đêm.

> [!TRY]
>
> Một khoa có 12 giường. Tháng 6 có 90 ca nhập viện, ALOS 3,6 ngày. Tính công suất giường và số giường cần ở mức 85%. Nếu ALOS còn 3,2 ngày thì sao?

> [!ANSWER]
>
> Số ngày giường là 90 × 3,6 = 324. Công suất là 324 / (12 × 30) = 90%.
>
> Mỗi đêm có 324 / 30 = 10,8 bệnh nhân. Số giường cần là 10,8 / 0,85 = 12,7, làm tròn lên 13, tức thiếu một giường.
>
> Với ALOS 3,2 ngày, mỗi đêm có 9,6 bệnh nhân và cần 11,3, tức 12 giường. Khoa đủ giường mà không phải mua thêm.

## Tóm lại

Đếm theo đêm, tính ngày vào và không tính ngày ra, rồi cắt phần nằm ngoài kỳ báo cáo. Công suất trung bình che đi những ngày quá tải, và thời gian chờ tăng rất nhanh khi khoa gần đầy. Xem trung vị cạnh ALOS, và tìm những ngày bệnh nhân chỉ còn chờ giấy tờ hay chờ xe trước khi nghĩ đến việc thêm giường.
