# Đếm từ khóa trong đánh giá

> Chủ đề: **Làm việc với chuỗi** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Marketing muốn biết khách nhắc đến miễn phí vận chuyển bao nhiêu lần trong các đánh giá.

## Hàm cần viết

```python
def count_keyword(reviews, keyword):
    ...
```

## Đối số

- **`reviews`**: list các giá trị (str): một đánh giá của khách
- **`keyword`**: một giá trị (str): từ khóa cần đếm, chữ thường

## Yêu cầu

- Đếm mọi lần xuất hiện của `keyword` trong tất cả đánh giá.
- Không phân biệt hoa thường: `FreeShip` cũng được tính.
- Gợi ý: `text.lower().count(keyword)`.

## Giá trị trả về

Một số `int`: tổng số lần.

## Ví dụ (Test case 1)

```python
reviews = ['small ok small slow fast',
 'ok nice fast slow freeship nice',
 'great small big small beautiful',
 'fast beautiful bi freeship g fast beautiful great',
 'beauti FREESHIP ful small be FreeShip autiful n FREESHIP ice big slow big']
keyword = 'freeship'

>>> count_keyword(reviews, keyword)
5
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
