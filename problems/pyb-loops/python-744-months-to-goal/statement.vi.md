# Bao nhiêu tháng để đạt mục tiêu tiết kiệm

> Chủ đề: **Vòng lặp** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Một nhân viên pha chế tiết kiệm để mở ki-ốt riêng. Sau bao nhiêu tháng số dư đạt mục tiêu?

## Hàm cần viết

```python
def months_to_goal(deposit, rate, goal):
    ...
```

## Đối số

- **`deposit`**: một giá trị (int): số tiền gửi thêm cuối mỗi tháng (VND)
- **`rate`**: một giá trị (float): lãi suất mỗi tháng, ví dụ 0.005
- **`goal`**: một giá trị (int): mục tiêu tiết kiệm (VND)

## Yêu cầu

- Bắt đầu với số dư 0.
- Mỗi tháng: `balance = balance * (1 + rate) + deposit`.
- Trả về tháng đầu tiên mà `balance >= goal`. Vòng lặp `while` hợp nhất cho bài này (cách làm nào cho đúng kết quả cũng được chấm đúng).

## Giá trị trả về

Một số `int`: số tháng.

## Ví dụ (Test case 1)

```python
deposit = 3000000
rate = 0.006
goal = 132000000

>>> months_to_goal(deposit, rate, goal)
40
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
