# Phân tích biến động KPI

"Doanh thu giảm 8%" là điểm bắt đầu công việc của analyst, không phải điểm kết thúc. Ban lãnh đạo muốn biết **vì sao** nó biến động, **có thật không**, và **cần làm gì**. Chủ đề này cung cấp một phương pháp lặp lại được: chọn đúng mốc so sánh, loại trừ lỗi dữ liệu, phân rã KPI, kiểm tra cơ cấu (mix), drill-down theo mức tác động, và kể lại bằng ba câu.

## 1. So với cái gì?

Một con số chỉ "biến động" khi đặt cạnh một mốc tham chiếu, và mỗi mốc trả lời một câu hỏi khác nhau:

| Mốc tham chiếu | Câu hỏi | Công thức |
|---|---|---|
| Target | Có đúng kế hoạch không? | (thực tế − target) / target |
| Kỳ trước (MoM, WoW) | Gần đây có gì thay đổi? | (kỳ này − kỳ trước) / kỳ trước |
| Cùng kỳ năm trước (YoY) | Có tăng trưởng không, sau khi loại yếu tố mùa vụ? | (kỳ này − năm trước) / năm trước |
| Dự báo / kỳ vọng | Con số này có bất thường không? | (thực tế − kỳ vọng) / kỳ vọng |

Luôn chia chênh lệch cho giá trị **mốc tham chiếu**, và nói rõ đang dùng mốc nào. Doanh thu có thể vừa +5% so với target vừa −3% so với tháng trước; cả hai đều đúng và đều cần giải thích.

Trong SQL, tính "kỳ trước" bằng window function chia theo từng nhóm, **trước khi** lọc về kỳ cần báo cáo:

```sql
WITH m AS (
  SELECT region, month, revenue,
         LAG(revenue) OVER (PARTITION BY region ORDER BY month) AS prev_revenue
  FROM monthly_revenue
)
SELECT region, revenue,
       ROUND((revenue - prev_revenue) * 100.0 / NULLIF(prev_revenue, 0), 2) AS mom_pct
FROM m
WHERE month = (SELECT MAX(month) FROM monthly_revenue);
```

Nếu lọc trước, tháng trước sẽ bị loại và `LAG` trả về NULL.

## 2. Biến động có thật không? Kiểm tra trước khi giải thích

Nhiều đợt "giảm" không phải do kinh doanh thay đổi. Hãy loại trừ những nguyên nhân sau trước:

- **Kỳ chưa trọn vẹn**: hôm nay, tuần này hay tháng này chưa kết thúc.
- **Lỗi pipeline dữ liệu**: thiếu event từ một phiên bản app, bảng nạp trễ, dòng bị nhân đôi.
- **Thay đổi định nghĩa**: một bộ lọc hoặc phiên bản metric đã đổi (kiểm tra metric dictionary).
- **Yếu tố lịch**: số ngày cuối tuần, ngày lễ, Tết rơi vào tháng 1 hay tháng 2, ngày nhận lương.
- **Dao động bình thường**: mức thay đổi có vượt ra ngoài biên độ thường thấy giữa các tuần không?

## 3. Phân rã: khối lượng × tỷ lệ

Phần lớn KPI là tích của các thành phần: Doanh thu = Số đơn × AOV; Số đơn = Số phiên × Conversion. Tổng thay đổi tách **chính xác** thành hai hiệu ứng:

![Phân rã khối lượng và tỷ lệ](/lessons/kpi-variance-analysis/volume-rate.svg)

- **Volume effect (hiệu ứng khối lượng)** = (số đơn − số đơn kỳ trước) × AOV kỳ trước
- **AOV effect (hiệu ứng tỷ lệ)** = (AOV − AOV kỳ trước) × số đơn kỳ này

**Ví dụ.**

| Tháng | Số đơn | AOV | Doanh thu |
|---|---|---|---|
| Tháng 5 | 10.000 | 300.000 | 3,00 tỷ |
| Tháng 6 | 9.000 | 310.000 | 2,79 tỷ |

- Thay đổi = −210 triệu.
- Volume effect = (9.000 − 10.000) × 300.000 = **−300 triệu**.
- AOV effect = (310.000 − 300.000) × 9.000 = **+90 triệu**.
- Kiểm tra: −300 triệu + 90 triệu = −210 triệu.

Câu chuyện giờ đã chính xác: số đơn giảm làm mất 300 triệu, được bù một phần nhờ giá trị giỏ hàng cao hơn. Mỗi hiệu ứng chỉ về một team khác nhau: khối lượng thuộc marketing và product, AOV thuộc ngành hàng và định giá.

Với ba thành phần (Số phiên × CR × AOV), áp dụng cùng logic theo từng bước, hoặc dùng thay đổi theo log: khi thay đổi nhỏ, % thay đổi của một tích ≈ tổng % thay đổi của các thành phần.

## 4. Mix effect (nghịch lý Simpson)

Tỷ lệ tổng có thể giảm trong khi **mọi** nhóm đều cải thiện, vì **cơ cấu** đã dịch chuyển sang nhóm có tỷ lệ thấp hơn.

![Mix effect (nghịch lý Simpson)](/lessons/kpi-variance-analysis/simpson.svg)

| Tuần | Thiết bị | Số phiên | Tỷ trọng | Số đơn | CR |
|---|---|---|---|---|---|
| W1 | Desktop | 40.000 | 40% | 2.000 | 5,00% |
| W1 | Mobile | 60.000 | 60% | 1.200 | 2,00% |
| W1 | **Tổng** | 100.000 | 100% | 3.200 | **3,20%** |
| W2 | Desktop | 30.000 | 25% | 1.560 | 5,20% |
| W2 | Mobile | 90.000 | 75% | 1.890 | 2,10% |
| W2 | **Tổng** | 120.000 | 100% | 3.450 | **2,88%** |

Conversion của cả desktop lẫn mobile đều **tăng**, nhưng conversion tổng lại **giảm**, vì một chiến dịch trên mobile đẩy tỷ trọng mobile từ 60% lên 75%. Kết luận "conversion xấu đi, cần sửa checkout" là sai.

Quy tắc: trước khi đổ lỗi cho hiệu suất, luôn trình bày **tỷ lệ của từng nhóm và tỷ trọng của từng nhóm** cạnh nhau.

## 5. Driver tree và drill-down

Vẽ KPI ở trên cùng và các thành phần bên dưới, rồi đi xuống nhánh biến động mạnh nhất:

```
Doanh thu (−8%)
├── Số phiên (−1%)
├── Conversion rate (−7%)
│   ├── Desktop (+0,2 điểm %)
│   └── Mobile (−1,1 điểm %)  ← App Android 5.3 (−2,4 điểm %) ← lỗi ở bước thanh toán
└── AOV (0%)
```

Khi so sánh hai kỳ theo nhiều chiều (khu vực, kênh, ngành hàng, nền tảng):

- Xếp hạng theo mức tác động **tuyệt đối**, không theo %: −60% ở một nhóm rất nhỏ ít quan trọng hơn −10% ở nhóm lớn nhất.
- Kiểm tra xem nhiều dòng đứng đầu có phải **cùng một vấn đề** nhìn qua các chiều khác nhau không (ví dụ "Android" và "khu vực miền Nam" có thể cùng là bản phát hành app mà phần lớn người dùng miền Nam đã cài).
- Dừng drill-down khi đã tới một nhóm có thể hành động (một bản phát hành, một ngân hàng, một chiến dịch).

## 6. Giải thích cho quản lý

Dùng ba câu: **chuyện gì** đã xảy ra (kèm con số và mốc so sánh), **vì sao** (nguyên nhân chính, có định lượng), **làm gì tiếp** (hành động, người phụ trách, tác động kỳ vọng).

> *Doanh thu tháng 6 giảm 8% so với tháng 5 (−210 triệu). Số đơn giảm làm mất 300 triệu, chủ yếu từ người dùng Android ở miền Nam sau lỗi thanh toán của app 5.3 ngày 12/6; AOV tăng bù lại 90 triệu. Team Engineering đã phát hành bản sửa ngày 20/6 và team Payments đã thêm cảnh báo; dự kiến số đơn phục hồi trong tháng 7.*

Đừng liệt kê mọi biểu đồ đã làm. Nêu kết luận trước, bằng chứng sau.

## 7. Sai lầm thường gặp

- Giải thích một đợt giảm mà thực ra là do kỳ chưa trọn vẹn hoặc lỗi pipeline.
- Báo cáo % thay đổi mà không có mốc tham chiếu hay giá trị tuyệt đối.
- Đổ lỗi cho hiệu suất trong khi thay đổi là do cơ cấu dịch chuyển.
- Xếp hạng kết quả drill-down theo % thay đổi.
- Dừng ở "conversion giảm" mà không tìm ra nhóm có thể hành động.

## Ghi nhớ

- Nói rõ mốc tham chiếu: target, kỳ trước, năm trước hoặc dự báo; chia cho mốc tham chiếu.
- Loại trừ kỳ chưa trọn vẹn, lỗi dữ liệu, thay đổi định nghĩa và yếu tố lịch trước tiên.
- Phân rã tích thành volume effect và rate effect; hai hiệu ứng cộng lại đúng bằng tổng thay đổi.
- Kiểm tra tỷ trọng các nhóm trước khi đổ lỗi cho hiệu suất của nhóm (mix effect).
- Drill-down theo tác động tuyệt đối tới một nhóm có thể hành động, và kể lại bằng ba câu.
