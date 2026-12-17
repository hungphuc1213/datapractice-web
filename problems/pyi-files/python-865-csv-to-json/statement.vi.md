# Chuyển CSV sang JSON

> Chủ đề: **Làm việc với file CSV & JSON** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Một đối tác muốn bản tóm tắt JSON theo từng nhà hàng.

## Hàm cần viết

```python
def to_json(csv_text):
    ...
```

## Đối số

- **`csv_text`**: một giá trị (str): nội dung file orders.csv

## Yêu cầu

- Gom các dòng CSV theo nhà hàng: `{nhà_hàng: {'orders': n, 'revenue': tổng qty × price}}`.
- Trả về **chuỗi** JSON tạo bởi `json.dumps(result, sort_keys=True)`.

## Giá trị trả về

Một chuỗi JSON.

## Ví dụ (Test case 1)

```python
csv_text = ('order_id,restaurant,dish,qty,price\n'
 'F0001,R04,che thai,3,65000\n'
 'F0002,R03,banh mi,1,45000\n'
 'F0003,R04,bun cha,1,45000\n'
 'F0004,R02,banh mi,4,25000\n'
 'F0005,R04,pho bo,4,70000\n'
 'F0006,R05,tra da,1,65000')

>>> to_json(csv_text)
('{"R02": {"orders": 1, "revenue": 100000}, "R03": {"orders": 1, "revenue": 45000}, "R04": '
 '{"orders": 3, "revenue": 520000}, "R05": {"orders": 1, "revenue": 65000}}')
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
