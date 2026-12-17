# Giá có VAT trong một dòng code

> Chủ đề: **Comprehension & cách lặp kiểu Python** · Độ khó: **dễ** · Dạng bài: **Viết lại cho gọn** · Ngôn ngữ: **Python**

## Đề bài

Code mẫu tạo list bằng vòng lặp. Hãy viết lại thành một list comprehension duy nhất.

## Hàm cần viết

```python
def with_vat(prices):
    ...
```

## Đối số

- **`prices`**: list các giá trị (int): giá trước VAT (VND)

## Yêu cầu

- Giá đã cộng 10% VAT, làm tròn đến đồng, cho mọi giá.
- Dùng list comprehension; không được dùng vòng lặp `for`.

## Giá trị trả về

List các số nguyên.

## Ví dụ (Test case 1)

```python
prices = [3101820, 175508, 1018767, 4303180, ...]  # 4 trên tổng 10

>>> with_vat(prices)
[3412002, 193059, 1120644, 4733498, 519682, 1192932, 3505807, 640947, ...]  # 10 phần tử
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
