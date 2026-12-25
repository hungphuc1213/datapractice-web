# Hiệu suất và lương thưởng

"Ở công ty mình, nam được trả cao hơn nữ 25%." Câu này đúng về mặt con số nhưng chưa giải thích được gì. Có thể mọi người bị trả khác nhau cho cùng một công việc, cũng có thể họ đang làm những công việc khác nhau. Hai tình huống này cần hai quyết định rất khác.

Bài này giúp bạn đánh giá một mức lương cao hay thấp, phân tích chênh lệch lương cho đúng, so sánh điểm đánh giá giữa các team, và đề xuất mức tăng lương có cơ sở.

## Khung lương và compa-ratio

Mỗi cấp bậc thường có một khung lương gồm mức tối thiểu, điểm giữa (midpoint) và mức tối đa. Điểm giữa là mức thị trường trả cho một người đã thành thạo công việc.

![Khung lương và compa-ratio](/lessons/hrm-performance-pay/range.vi.svg)

```formula
Compa-ratio = lương ÷ midpoint của khung
Vị trí trong khung = (lương − tối thiểu) ÷ (tối đa − tối thiểu)
```

Hãy xem hai nhân viên cùng nhận 27 triệu đồng:

| | Cấp bậc | Khung (triệu) | Compa-ratio | Vị trí |
|---|---|---|---|---|
| Nam | Analyst | 20 đến 30, midpoint 25 | 27 / 25 = 1,08 | 70% |
| Vy | Senior | 28 đến 42, midpoint 35 | 27 / 35 = 0,77 | dưới mức tối thiểu |

Cùng một mức lương nhưng hoàn cảnh trái ngược. Nam đang ở phần trên của khung, còn Vy chưa đạt cả mức tối thiểu của vị trí Senior, nên rất dễ bị công ty khác mời đi. Đây là lý do nên so lương với khung của vị trí thay vì so trực tiếp giữa hai người.

| Compa-ratio | Cách đọc thông thường |
|---|---|
| Dưới 0,80 | Trả thấp rõ rệt, nguy cơ nghỉ việc |
| 0,80 đến 1,20 | Bình thường, tùy kinh nghiệm |
| Trên 1,20 | Ít dư địa tăng lương, hãy nghĩ đến thăng cấp |

## Chênh lệch lương

![Chênh lệch lương trước và sau điều chỉnh](/lessons/hrm-performance-pay/gap.vi.svg)

```formula
Chênh lệch = (trung bình nam − trung bình nữ) ÷ trung bình nam
```

Có hai cách tính, và mỗi cách trả lời một câu hỏi. Chênh lệch **chưa điều chỉnh** so trung bình của tất cả nam với tất cả nữ, cho biết ai đang giữ những vị trí lương cao. Chênh lệch **đã điều chỉnh** so những người cùng cấp bậc và công việc, cho biết việc như nhau có được trả như nhau không.

Ví dụ trong một công ty:

| Cấp bậc | Số nữ | Trung bình | Số nam | Trung bình |
|---|---|---|---|---|
| Junior | 80 | 20 tr | 40 | 20 tr |
| Senior | 20 | 40 tr | 60 | 40 tr |
| Tất cả | 100 | 24 tr | 100 | 32 tr |

Tính chung, chênh lệch là (32 − 24) / 32 = 25%. Trong từng cấp bậc, chênh lệch bằng 0. Vậy không ai bị trả thấp hơn cho cùng một công việc, nhưng trong 80 senior chỉ có 20 người là nữ. Điều cần xem xét là việc thăng cấp đang diễn ra thế nào.

Vì vậy, bạn nên luôn trình bày cả hai con số. Nếu chỉ đưa ra chênh lệch đã điều chỉnh bằng 0, người đọc sẽ tưởng mọi thứ đều ổn.

## So sánh điểm đánh giá giữa các team

Có quản lý cho hầu hết nhân viên 5 điểm, có quản lý chỉ cho 3 điểm với cùng chất lượng công việc. Nếu thưởng theo điểm, team của người quản lý nghiêm khắc sẽ chịu thiệt. Một cách xử lý là so điểm của mỗi người với trung bình của team:

| | Điểm | Trung bình team | Chênh lệch |
|---|---|---|---|
| Tú (team A) | 4,5 | 4,7 | −0,2 |
| Mai (team B) | 3,8 | 3,1 | +0,7 |

Nhìn điểm thì Tú cao hơn Mai. So với team của mình, Mai lại là người nổi bật hơn hẳn. Con số này chưa đủ để kết luận, nhưng là điểm bắt đầu tốt cho buổi họp mà các quản lý cùng ngồi lại thống nhất cách chấm, thường gọi là calibration.

## Đề xuất mức tăng lương

Nhiều công ty kết hợp hiệu suất với vị trí hiện tại trong khung lương:

| | Compa dưới 0,90 | 0,90 đến 1,10 | Trên 1,10 |
|---|---|---|---|
| Xuất sắc | 10% | 7% | 4% |
| Tốt | 7% | 4% | 2% |
| Yếu | 0% | 0% | 0% |

Hai người có cùng hiệu suất có thể nhận mức tăng khác nhau. Người đang ở xa dưới điểm giữa được tăng nhiều hơn, nhờ vậy lương dần cân bằng lại.

```python
df["compa"] = df["salary"] / df["midpoint"]
gap = df.pivot_table(index="level", columns="gender", values="salary", aggfunc="mean")
gap["gap_pct"] = (gap["M"] - gap["F"]) / gap["M"] * 100
```

Dữ liệu lương rất nhạy cảm. Bạn nên làm việc với mã nhân viên thay cho tên, không công bố trung bình của nhóm dưới 5 người, và không gửi file qua e-mail.

> [!TRY]
>
> Cấp Junior có 50 nữ và 50 nam, đều nhận trung bình 18 triệu. Cấp Senior có 30 nữ nhận trung bình 36 triệu và 70 nam nhận trung bình 40 triệu. Bạn tính chênh lệch lương ở từng cấp bậc và trong toàn công ty.

> [!ANSWER]
>
> Junior không có chênh lệch. Senior chênh lệch (40 − 36) / 40 = 10%.
>
> Tính toàn công ty, trung bình của nữ là (50 × 18 + 30 × 36) / 80 = 24,75 triệu, của nam là (50 × 18 + 70 × 40) / 120 = 30,83 triệu. Chênh lệch là 19,7%.
>
> Như vậy có hai vấn đề: chênh lệch thật 10% trong nhóm senior, và số nữ ở cấp senior còn ít. Trước khi kết luận, bạn kiểm tra thêm kinh nghiệm và nhóm công việc của các senior.

## Tóm lại

Muốn biết một mức lương cao hay thấp, hãy so với khung của vị trí. Khi nói về chênh lệch lương, bạn đưa ra cả con số chung lẫn con số trong cùng cấp bậc. Điểm đánh giá chỉ có ý nghĩa khi so với trung bình của chính team đó. Và luôn bảo vệ thông tin lương của từng người.
