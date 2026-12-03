# Báo cáo SLA phản hồi đầu tiên

> Chủ đề: **Ngày giờ & biểu thức chính quy** · Độ khó: **khó** · Dạng bài: **Case tổng hợp** · Ngôn ngữ: **Python**

## Đề bài

CSKH cam kết phản hồi đầu tiên trong vòng 2 giờ. Tin nhắn đến không theo thứ tự.

## Hàm cần viết

```python
def sla_report(messages):
    ...
```

## Đối số

- **`messages`**: list các dict, mỗi dòng một dict:
    - `ticket` (str): mã ticket
    - `sender` (str): 'customer' hoặc 'agent'
    - `sent_at` (str): thời điểm 'YYYY-MM-DD HH:MM'

## Yêu cầu

- Mỗi ticket bắt đầu bằng tin nhắn của khách.
- Phản hồi đầu tiên = tin nhắn agent sớm nhất; số phút giữa hai tin.
- Trả về `{'tickets': n, 'answered': n, 'avg_first_response_min': x (1 chữ số), 'within_2h_pct': y (1 chữ số, % trên tổng ticket được trả lời trong ≤ 120 phút)}`.

## Giá trị trả về

Một dict.

## Ví dụ (Test case 1)

```python
messages = [{'ticket': 'K003', 'sender': 'customer', 'sent_at': '2026-03-11 08:54'},
 {'ticket': 'K002', 'sender': 'customer', 'sent_at': '2026-03-11 12:03'},
 {'ticket': 'K007', 'sender': 'customer', 'sent_at': '2026-03-10 10:21'},
 {'ticket': 'K005', 'sender': 'customer', 'sent_at': '2026-03-10 12:27'}, ...]  # 4 trên tổng 13

>>> sla_report(messages)
{'tickets': 7, 'answered': 5, 'avg_first_response_min': 101.0, 'within_2h_pct': 57.1}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
