# Thử nghiệm marketing

Sau hai ngày thử nghiệm, phiên bản B của trang sản phẩm có tỷ lệ mua cao hơn 18%. Team chuyển toàn bộ khách sang B, rồi một tháng sau doanh số vẫn y như cũ. Không ai gian lận cả, họ chỉ dừng thử nghiệm đúng vào một thời điểm may mắn.

Bài này đi qua toàn bộ một A/B test, từ lên kế hoạch, tính số khách cần có, kiểm tra việc chia nhóm, cho đến đọc kết quả và quyết định có triển khai hay không.

## Lên kế hoạch trước khi chạy

| Thành phần | Ví dụ |
|---|---|
| Giả thuyết | Ảnh do khách chụp giúp người mua yên tâm hơn |
| Đơn vị | Một khách hàng, luôn ở cùng một nhóm |
| Chỉ số chính | Số đơn / số khách ghé |
| Guardrail | Tỷ lệ hoàn tiền không được tăng |
| Cỡ mẫu và thời gian | 6.200 mỗi nhóm, tối thiểu 14 ngày |

Chỉ nên có một chỉ số chính được dùng để quyết định. Nếu bạn xem hai mươi chỉ số cùng lúc, gần như chắc chắn sẽ có một chỉ số trông khác biệt chỉ vì ngẫu nhiên. **Guardrail** là chỉ số bạn không muốn làm xấu đi, dù chỉ số chính có tăng.

Thời gian thử nghiệm nên là số tuần chẵn, vì khách mua sắm ngày Chủ nhật rất khác ngày thứ Ba. Chạy 14 ngày thì mỗi thứ trong tuần xuất hiện đúng hai lần.

## Cần bao nhiêu khách?

Mức chênh lệch muốn phát hiện càng nhỏ thì càng cần nhiều khách. Có một công thức gần đúng rất tiện, ứng với độ tin cậy 95% và khả năng phát hiện 80%:

```formula
Số khách mỗi nhóm ≈ 16 × p × (1 − p) ÷ d²
```

Trong đó `p` là tỷ lệ mua hiện tại, còn `d` là mức chênh lệch nhỏ nhất mà bạn quan tâm.

Muốn phát hiện mức tăng từ 4% lên 5%, bạn cần 16 × 0,04 × 0,96 / 0,0001 = 6.144 khách mỗi nhóm. Muốn phát hiện mức tăng chỉ bằng một nửa, từ 4,0% lên 4,5%, số khách phải gấp bốn, tức 24.576 mỗi nhóm. Vì vậy shop nhỏ nên thử những thay đổi lớn. Những thứ như màu nút bấm sẽ không đủ khách để kết luận.

## Kiểm tra việc chia nhóm

Bạn định chia khách đều cho hai phiên bản, nhưng nhận về 10.000 khách ở A và 10.600 ở B. Đây là ngẫu nhiên hay có lỗi? Phép kiểm tra này gọi là **SRM** (sample ratio mismatch).

```formula
z = (số khách ở B − số kỳ vọng) ÷ √(tổng × 0,25)
```

Tổng cộng có 20.600 khách, mỗi nhóm đáng lẽ có 10.300. Vậy z = 300 / √5.150 = 4,2. Khi z lớn hơn 3, ngẫu nhiên không còn là lời giải thích hợp lý. Có thể phiên bản A tải chậm nên một số khách bỏ đi trước khi được đếm. Trong trường hợp này, bạn sửa lỗi rồi chạy lại, vì kết quả hiện có không còn đáng tin.

## Đọc kết quả

Giả sử A có 400 đơn từ 10.000 khách (4,0%) và B có 460 đơn từ 10.000 khách (4,6%). Chênh lệch là 0,6 điểm phần trăm. Để biết con số này chắc chắn đến đâu, bạn tính sai số chuẩn:

```python
import numpy as np

p = (400 + 460) / 20_000
se = np.sqrt(p * (1 - p) * (1/10_000 + 1/10_000))
z = (460/10_000 - 400/10_000) / se      # 2.09
```

Sai số chuẩn ở đây là 0,29 điểm, và z bằng 2,1, vượt mốc 1,96 của độ tin cậy 95%. Khoảng tin cậy là 0,6 ± 1,96 × 0,29, tức từ khoảng 0,0 đến 1,2 điểm. B có lẽ tốt hơn, nhưng mức tăng thật có thể gần bằng 0. Trong báo cáo, bạn nên ghi cả khoảng này thay vì chỉ viết "B thắng".

![Ba khoảng tin cậy](/lessons/mkt-experiments/intervals.vi.svg)

| Kết quả | Bạn nói gì |
|---|---|
| Toàn bộ khoảng nằm trên 0 | B tốt hơn, trong khoảng từ x đến y |
| Khoảng chứa số 0 | Chưa chứng minh được. Điều này không chứng minh "không có tác động" |
| Guardrail bị ảnh hưởng | Không triển khai, dù chỉ số chính nói gì |

> [!WARNING] Đừng dừng sớm khi thấy kết quả đẹp
>
> Nếu ngày nào cũng xem kết quả và dừng ngay lần đầu thấy khác biệt, bạn sẽ thường xuyên tìm ra "người thắng" kể cả khi A và B giống hệt nhau. Hãy chốt ngày kết thúc từ đầu rồi giữ đúng ngày đó.

> [!TRY]
>
> Sau 14 ngày, tỷ lệ mua của A là 3,0% và của B là 3,3%, khoảng tin cậy từ −0,1 đến +0,7 điểm. Tỷ lệ hoàn tiền của A là 4%, của B là 7%. Product manager nhắn: "B tốt hơn 10%, triển khai thôi." Bạn trả lời thế nào?

> [!ANSWER]
>
> Chưa nên triển khai. Khoảng tin cậy có chứa số 0 nên mức tăng chưa được chứng minh, và tỷ lệ hoàn tiền tăng từ 4% lên 7% là dấu hiệu xấu.
>
> Kể cả khi mức tăng là thật, phần đơn không bị hoàn của B là 3,3% × 93% = 3,07%, so với 3,0% × 96% = 2,88% của A. Mức tăng chỉ còn 6,6%, chưa kể chi phí xử lý hoàn tiền. Bạn nên tìm hiểu vì sao khách trả hàng trước đã.

## Tóm lại

Bạn cần chốt chỉ số chính, số khách và ngày kết thúc trước khi bắt đầu, rồi kiểm tra việc chia nhóm trước khi đọc kết quả. Hãy báo cáo kèm khoảng tin cậy. Khi kết quả chưa có ý nghĩa thống kê, điều đó chỉ cho biết bạn chưa đủ bằng chứng, hai phiên bản vẫn có thể khác nhau.
