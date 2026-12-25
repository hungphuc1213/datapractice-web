# Ngân hàng kiếm tiền thế nào

Một cửa hàng mua hàng về rồi bán lại với giá cao hơn. Ngân hàng cũng làm tương tự, chỉ khác món hàng là tiền. Họ nhận tiền gửi với lãi suất 3,4% rồi cho vay với lãi suất 9,1%.

Bài này giải thích hai nguồn thu của ngân hàng, cách tính biên lãi, vì sao ngân hàng nào cũng muốn bạn mở tài khoản nhận lương, và một lỗi về số dư mà người mới làm phân tích rất hay mắc.

## Hai nguồn thu nhập

Nguồn lớn nhất là **net interest income** (NII, thu nhập lãi thuần), tức lãi thu được trừ lãi phải trả. Nguồn thứ hai là phí từ thẻ, chuyển tiền và bảo hiểm. Thu phí không cần dùng đến vốn nên ngân hàng rất thích nguồn này.

![Chênh lệch lãi suất và thu nhập phí](/lessons/bnk-business-model/bank-model.vi.svg)

Từ hai nguồn đó, ngân hàng trả chi phí hoạt động và bù cho những khoản vay không thu hồi được. Lấy một khoản vay 100 triệu đồng trong một năm: lãi thu về 9,1 triệu, lãi trả cho người gửi 3,4 triệu, còn lại 5,7 triệu. Trừ tiếp 1,0 triệu tổn thất tín dụng dự kiến và 2,2 triệu chi phí hoạt động, ngân hàng còn 2,5 triệu trước thuế.

## NIM, biên lãi của ngân hàng

```formula
NIM = net interest income quy năm / tài sản sinh lãi bình quân
```

Tài sản sinh lãi gồm khoản vay, trái phiếu và tiền gửi ở ngân hàng khác. Tòa nhà hay tiền mặt trong két không sinh lãi nên không tính.

Ví dụ trong một quý, thu nhập lãi thuần là 450 tỷ. Tài sản sinh lãi đầu kỳ là 48.000 tỷ, cuối kỳ 52.000 tỷ, bình quân 50.000 tỷ. Biên lãi của quý bằng 450 / 50.000 = 0,9%, nhân 4 để quy ra năm được 3,6%.

Vì sao phải lấy bình quân? Thu nhập được tạo ra trong suốt cả quý, còn số cuối kỳ chỉ phản ánh ngày cuối cùng. Nếu chia cho 52.000 tỷ, bạn sẽ ra 3,46% và tưởng biên lãi đang giảm, trong khi thật ra ngân hàng chỉ đang lớn lên.

## CASA, nguồn vốn rẻ

**CASA** là tiền trong tài khoản thanh toán và tiết kiệm không kỳ hạn, khách rút lúc nào cũng được nên lãi suất gần như bằng 0. Tiền gửi có kỳ hạn thì đắt hơn nhiều.

```formula
CASA ratio = số dư CASA / tổng tiền gửi
```

Giả sử CASA tốn 0,2% và tiền gửi có kỳ hạn tốn 5,0%. Khi CASA chiếm 30%, chi phí vốn trung bình là 0,3 × 0,2 + 0,7 × 5,0 = 3,56%. Khi CASA lên 40%, chi phí còn 0,4 × 0,2 + 0,6 × 5,0 = 3,08%. Với 50.000 tỷ tiền gửi, mức giảm 0,48 điểm này tương đương 240 tỷ mỗi năm. Vậy nên các ngân hàng mới tranh nhau tài khoản nhận lương và miễn phí chuyển tiền.

## Đừng cộng số dư theo thời gian

| Loại | Ví dụ | Theo thời gian |
|---|---|---|
| Stock (thời điểm) | số dư, dư nợ, số khách hàng | lấy giá trị cuối hoặc trung bình |
| Flow (phát sinh) | giao dịch, tiền lãi, giải ngân | cộng lại |

Số dư giống như một tấm ảnh chụp tại một thời điểm. Nếu cộng số dư của từng ngày trong tháng, bạn sẽ được một con số lớn gấp khoảng ba mươi lần thực tế. Khi không chắc, hãy nghĩ đến tài khoản của chính bạn: cộng các lần chuyển khoản của tháng 1 và tháng 2 thì có nghĩa, còn cộng số dư của hai tháng thì không.

Khi cần số liệu cuối tháng, bạn chọn một ngày chung cho mọi tài khoản:

```sql
SELECT MAX(balance_date) AS month_end
FROM daily_balances
GROUP BY DATE_TRUNC('month', balance_date);
```

Nếu lấy ngày cuối cùng của từng tài khoản, một tài khoản đã đóng từ ngày 3 vẫn sẽ được tính vào ngày 31.

> [!TRY]
>
> Tổng tiền gửi ngày 31/5 là bao nhiêu?
>
> | Tài khoản | Bản ghi cuối | Số dư |
> |---|---|---|
> | A | 31/5 | 50 |
> | B | 31/5 | 20 |
> | C | 3/5 (đã đóng) | 10 |

> [!ANSWER]
>
> Tổng là 70. Tài khoản C không còn tồn tại vào ngày 31/5 nên không được tính.
>
> Một query lấy bản ghi cuối của từng tài khoản sẽ ra 80, tức là tính cả số tiền đã rời đi bốn tuần trước. Cách đúng là tìm ngày cuối của tháng, rồi đọc mọi tài khoản tại đúng ngày đó.

## Tóm lại

Ngân hàng sống nhờ chênh lệch lãi suất và phí dịch vụ. Khi tính NIM, bạn dùng tài sản sinh lãi bình quân và quy về một năm. Giao dịch thì cộng được theo thời gian, còn số dư thì chỉ lấy tại một ngày hoặc lấy trung bình.
