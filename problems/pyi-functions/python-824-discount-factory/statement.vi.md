# Hàm tạo hàm giảm giá (closure)

> Chủ đề: **Hàm nâng cao** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Viết `make_discount(pct)` **trả về một hàm**: hàm được trả về nhận một giá và áp mức giảm đó.

## Hàm cần viết

```python
def make_discount(pct):
    def apply(price):
        ...
    return apply
```

Bài chấm chạy code của bạn qua một hàm điều khiển `run_offers(offers)` trên dữ liệu bên dưới và so sánh kết quả thu được.

## Đối số

- **`offers`**: list các dict, mỗi dòng một dict:
    - `pct` (int): phần trăm giảm
    - `price` (int): giá vé

## Yêu cầu

- `make_discount(20)(100000)` → 80000.
- Làm tròn đến đồng.
- Bài chấm gọi `make_discount(pct)(price)` cho từng ưu đãi.

## Giá trị trả về

Mỗi lần gọi hàm được trả về cho ra một số int.

## Ví dụ (Test case 1)

```python
offers = [{'pct': 20, 'price': 120000},
 {'pct': 20, 'price': 120000},
 {'pct': 15, 'price': 65000},
 {'pct': 10, 'price': 90000},
 {'pct': 20, 'price': 75000}]

>>> run_offers(offers)
[96000, 96000, 55250, 81000, 60000]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
