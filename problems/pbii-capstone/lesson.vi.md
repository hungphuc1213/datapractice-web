# Dự án cuối khóa: báo cáo ban giám đốc

Thứ Sáu, ban giám đốc UrbanCart họp để xem lại nửa đầu năm 2026. Họ có 20 phút, và câu hỏi thật sự không phải là "doanh thu bao nhiêu", mà là "sáu tháng tới nên làm gì khác đi".

Bạn đã có đủ công cụ: nhiều bảng fact, context transition, so sánh công bằng theo thời gian, phân tích khách hàng. Bài này ghép chúng lại thành một trang báo cáo. Bốn bài tập phía sau là bốn phần của trang đó.

## 1. Bắt đầu từ câu hỏi, chưa mở Power BI

Trước khi kéo visual đầu tiên, hãy viết ra những câu ban giám đốc sẽ hỏi, theo đúng thứ tự họ sẽ hỏi:

| Câu hỏi | Cần tính | Bài tập |
|---|---|---|
| Có đạt chỉ tiêu không? | doanh thu, chỉ tiêu, tăng trưởng | Phần 1 |
| Vì sao lại như vậy? | khách rời đi, khách mới, khách ở lại | Phần 2 |
| Có nên nhập thêm hàng không? | tồn kho, số tháng bán hết | Phần 3 |
| Vậy nên làm gì? | phần còn thiếu, cách bù, khuyến nghị | Phần 4 |

Mỗi câu thành một khối trên trang, đặt từ trên xuống dưới. Người chỉ đọc 10 giây vẫn phải nắm được dòng đầu tiên.

![Bố cục trang báo cáo, mỗi khối trả lời một câu hỏi](/lessons/pbii-capstone/board-page.vi.svg)

Số liệu nào không trả lời câu nào trong bảng thì để sang trang chi tiết, hoặc bỏ hẳn.

## 2. Đạt hay chưa đạt: 0,1 điểm đổi cả kết luận

Doanh thu sáu tháng là 619,3 triệu, chỉ tiêu là 614 triệu. Chia ra được 100,9%, vậy là đạt?

Chưa chắc. Trong 619,3 triệu có 6,1 triệu của vùng Unknown, tức những khách chưa có thông tin vùng. Không ai đặt chỉ tiêu cho vùng này. Nếu chỉ tính ba vùng có chỉ tiêu:

| | Doanh thu | Chỉ tiêu | Tỷ lệ đạt |
|---|---|---|---|
| Central | 140,2 triệu | 154 triệu | 91,0% |
| North | 211,3 triệu | 201 triệu | 105,1% |
| South | 261,7 triệu | 259 triệu | 101,0% |
| **Ba vùng** | **613,2 triệu** | **614 triệu** | **99,9%** |

Nguyên tắc: **tử số và mẫu số phải nói về cùng một nhóm**. Khi tính tỷ lệ ở dòng Total, hãy tự hỏi có dòng nào chỉ góp vào một vế không.

Cách làm là đi qua từng vùng và chỉ cộng vùng có chỉ tiêu:

```dax
Revenue with Target =
SUMX (
    VALUES ( dim_customer[region] ),
    IF ( NOT ISBLANK ( [Target to Date] ), [Revenue] )
)
```

Đừng giấu 6,1 triệu kia. Hãy để vùng Unknown hiện trong bảng, tỷ lệ đạt để trống, và ghi chú một dòng. Nếu người khác tự cộng ra 619,3 triệu mà báo cáo không giải thích, họ sẽ ngờ cả những con số còn lại.

## 3. Vì sao giảm: tách phần chênh lệch

So với cùng kỳ 2025, doanh thu giảm 75,9 triệu, tức 10,9%. Có hai cách giải thích rất khác nhau: khách mua ít đi, hoặc ít khách hơn. Mỗi cách dẫn tới một việc phải làm khác nhau, nên cần tách ra:

- **Lost**: khách có mua ở kỳ trước, kỳ này không mua.
- **Gained**: khách có mua ở kỳ này, kỳ trước không mua.
- **Kept**: khách mua ở cả hai kỳ, và họ chi nhiều hơn hay ít hơn.

![Từ 695,2 triệu xuống 619,3 triệu](/lessons/pbii-capstone/bridge.vi.svg)

Khách ở lại chi nhiều hơn 10,9 triệu. Vậy "khách mua ít đi" là sai. Vấn đề nằm ở chỗ 177 khách đã ngừng mua, mang theo 408 triệu, trong khi 133 khách thêm vào chỉ bù được 321,2 triệu.

Khi viết DAX, hãy chú ý bảng khách mà bạn đi qua. `VALUES ( fact_orders[customer_id] )` chỉ có những khách phát sinh đơn trong kỳ đang lọc, nên đa số khách đã rời đi sẽ không nằm trong đó. Hãy đi từ `dim_customer`.

> [!WARNING] "Lost" chưa chắc là mất hẳn
>
> Ở đây Lost chỉ có nghĩa là không mua trong sáu tháng đầu năm 2026. Có người sẽ quay lại vào mùa cuối năm. "Gained" cũng gồm cả khách cũ từ năm 2024 nay mua lại. Hãy ghi định nghĩa ngay dưới biểu đồ.

## 4. Có nên nhập thêm hàng không

Biết kho còn 5.606 sản phẩm thì chưa quyết định được gì. Câu hỏi đúng là: với tốc độ bán hiện tại, số hàng đó bán được **bao lâu**?

> Số tháng bán hết = tồn kho cuối kỳ ÷ số lượng bán trung bình mỗi tháng

Tử số là số dư, chỉ lấy lần đếm cuối. Mẫu số là dòng chảy, phải cộng theo thời gian. Hãy lấy trọn 12 tháng gần nhất, vì tháng 11 bán gần gấp 1,8 lần tháng 7.

![Số tháng bán hết của từng ngành hàng](/lessons/pbii-capstone/cover.vi.svg)

Fashion thấp nhất cũng đủ bán gần 16 tháng, còn Electronics đủ hơn 40 tháng. Tiền đang nằm trong kho. Câu trả lời cho phòng mua hàng là chưa nhập thêm.

## 5. Từ con số đến khuyến nghị

"Miền Trung đạt 91%" mới là quan sát. Ban giám đốc cần câu tiếp theo. Một khuyến nghị dùng được có đủ bốn phần:

| Phần | Ví dụ |
|---|---|
| Kết luận | Miền Trung là vùng duy nhất chưa đạt chỉ tiêu, còn thiếu 13,8 triệu. |
| Bằng chứng | Khách rời đi ở vùng này từng chi 93,6 triệu trong cùng kỳ năm trước. |
| Việc cần làm | Gọi lại khách cũ, đồng thời tìm thêm khách mới, vì phải kéo lại 14,8% phần đã mất mới bù đủ. |
| Giả định | Kéo lại tối đa 10% là mức khả thi. |

Phần cuối hay bị quên nhất. Mức 10% không tính ra từ dữ liệu, đó là một đánh giá. Khi viết rõ ra, người đọc có thể phản biện đúng chỗ, thay vì nghi ngờ cả báo cáo.

Còn một điểm về dòng Total. Miền Bắc dư 10,3 triệu, miền Nam dư 2,7 triệu, miền Trung thiếu 13,8 triệu. Trừ qua trừ lại thì cả công ty chỉ thiếu 0,8 triệu, nghe như không có gì phải lo. Nhưng câu hỏi ở đây là "vùng nào cần giúp", nên Total phải **cộng phần thiếu** của từng vùng:

```dax
Gap to Target =
SUMX (
    VALUES ( dim_customer[region] ),
    IF (
        NOT ISBLANK ( [Target to Date] ),
        MAX ( [Target to Date] - [Revenue], 0 )
    )
)
```

## 6. Kiểm tra trước khi gửi

Dành 15 phút cho danh sách này. Nó rẻ hơn nhiều so với một con số sai ngay trong cuộc họp.

1. **Đối chiếu tổng.** Doanh thu trên trang có khớp với báo cáo của phòng kế toán không? Nếu lệch, bạn giải thích được phần lệch chưa?
2. **Cộng thử các phần.** Lost + Gained + Kept có đúng bằng Change không, ở từng vùng và cả dòng Total?
3. **So đúng kỳ.** Mọi con số "so với năm trước" có dừng ở 30/6/2025 không?
4. **Tìm ô trống.** Vùng không có chỉ tiêu hiện ra thế nào: để trống, 0% hay bị báo đỏ?
5. **Thử slicer.** Chọn một vùng, hai vùng, rồi bỏ chọn hết. Tiêu đề còn đúng không?
6. **Nhờ người khác đọc.** Đưa trang cho một đồng nghiệp trong 30 giây rồi hỏi họ rút ra điều gì. Nếu khác ý bạn, hãy sửa trang.

Khi trình bày, hãy nói khuyến nghị trước rồi mới đến số liệu. Nếu cuộc họp bị cắt ngắn, ban giám đốc vẫn đã nghe phần quan trọng nhất.

> [!TRY]
>
> Một đồng nghiệp viết khuyến nghị: "Doanh thu giảm 10,9%. Đề xuất giảm giá 10% cho toàn bộ khách hàng để kích cầu." Dựa vào những con số trong bài, bạn góp ý thế nào?

> [!ANSWER]
>
> Đề xuất này không khớp với nguyên nhân. Khách ở lại không mua ít đi, họ chi nhiều hơn 10,9 triệu. Giảm giá cho tất cả nghĩa là giảm luôn doanh thu từ nhóm đang mua đều, trong khi nhóm đã rời đi chưa chắc biết có ưu đãi.
>
> Hướng hợp hơn: liên hệ riêng 177 khách đã ngừng mua, bắt đầu từ miền Trung vì đây là vùng duy nhất chưa đạt chỉ tiêu. Hãy thử với một nhóm nhỏ trước, đo tỷ lệ quay lại, rồi mới mở rộng. Cũng cần nói rõ rằng dữ liệu cho biết **ai** đã rời đi, nhưng chưa cho biết **vì sao**.

## Tóm lại

Đi từ câu hỏi đến trang báo cáo, không đi ngược lại. Tử số và mẫu số phải cùng phạm vi. Tách phần chênh lệch trước khi giải thích nó. Và kết thúc bằng một việc cần làm, kèm giả định viết rõ ràng.

Hoàn thành bốn bài tập là bạn đã đi hết khóa Intermediate Power BI.
