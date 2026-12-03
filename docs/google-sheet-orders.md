# Theo dõi đăng ký Premium trên Google Sheet

Mỗi khi học viên đăng ký (tạo đơn), bấm "Tôi đã chuyển khoản", hoặc admin xác nhận / từ chối, API gửi một bản ghi JSON tới Google Apps Script. Script ghi vào Google Sheet theo nguyên tắc **mỗi mã đơn một dòng**: lần đầu thêm dòng mới, các lần sau cập nhật trạng thái trên chính dòng đó. Giống như xem câu trả lời của Google Form.

## 1. Tạo Sheet và script (khoảng 5 phút)
1. Tạo một Google Sheet mới, đặt tên tùy ý (ví dụ "LYDATA - Đăng ký Premium").
2. Vào menu **Tiện ích mở rộng → Apps Script**, xóa hết code mẫu rồi dán đoạn code dưới đây.
3. Đặt mật khẩu bí mật: bấm **Cài đặt dự án (bánh răng) → Thuộc tính tập lệnh → Thêm thuộc tính**. Tên là `SECRET`, giá trị là một chuỗi ngẫu nhiên dài, ví dụ `lydata-7f3k9q2m8x`.
4. Bấm **Triển khai → Tùy chọn triển khai mới → Loại: Ứng dụng web**:
   - Thực thi dưới dạng: **Tôi**
   - Người có quyền truy cập: **Bất kỳ ai**
   - Bấm Triển khai, cấp quyền cho tài khoản Google của bạn, rồi **chép URL** dạng `https://script.google.com/macros/s/.../exec`.

```javascript
// LYDATA: one row per Premium order, updated on every event (created, transferred, paid, rejected).
const SHEET_NAME = 'Đăng ký';
const HEADERS = [
  'Mã đơn', 'Thời gian đăng ký', 'Trạng thái', 'Gói', 'Số tháng', 'Số tiền (VND)',
  'Họ và tên', 'Số điện thoại', 'Email', 'Nghề nghiệp', 'Mục tiêu khi tham gia chương trình',
  'Email sinh viên', 'Tài khoản web', 'Ngân hàng', 'Báo đã chuyển lúc', 'Xác nhận / từ chối lúc', 'Ghi chú',
  'Cập nhật lần cuối',
];
const STATUS_VI = {
  pending: 'Chờ thanh toán', transferred: 'Đã báo chuyển khoản', paid: 'Đã xác nhận',
  rejected: 'Từ chối', cancelled: 'Đã hủy',
};

function doPost(e) {
  const data = JSON.parse(e.postData.contents);
  const secret = PropertiesService.getScriptProperties().getProperty('SECRET');
  if (!secret || data.secret !== secret) {
    return ContentService.createTextOutput(JSON.stringify({ ok: false, error: 'forbidden' }));
  }
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const sheet = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);
    if (sheet.getLastRow() === 0) {
      sheet.appendRow(HEADERS);
      sheet.setFrozenRows(1);
      sheet.getRange(1, 1, 1, HEADERS.length).setFontWeight('bold');
    }
    const row = [
      data.code, data.created_at, STATUS_VI[data.status] || data.status,
      data.audience === 'student' ? 'Sinh viên' : 'Cá nhân', data.months, data.amount,
      data.full_name, "'" + data.phone, data.email, data.occupation, data.goal,
      data.student_email, data.account_email, data.bank, data.transferred_at, data.decided_at, data.note,
      Utilities.formatDate(new Date(), 'Asia/Ho_Chi_Minh', 'dd/MM/yyyy HH:mm:ss'),
    ];
    const last = sheet.getLastRow();
    const codes = last > 1 ? sheet.getRange(2, 1, last - 1, 1).getValues().map(r => r[0]) : [];
    const index = codes.indexOf(data.code);
    if (index >= 0) {
      sheet.getRange(index + 2, 1, 1, row.length).setValues([row]);
    } else {
      sheet.appendRow(row);
    }
    return ContentService.createTextOutput(JSON.stringify({ ok: true }));
  } finally {
    lock.releaseLock();
  }
}
```

## 2. Khai báo cho web
Thêm vào `.env` trên máy chạy API:
```
GOOGLE_SHEET_WEBHOOK_URL=https://script.google.com/macros/s/.../exec
GOOGLE_SHEET_SECRET=lydata-7f3k9q2m8x
```
(giá trị `SECRET` phải giống hệt ở bước 1.3), rồi chạy `scripts\update_local.cmd`. Trên server: chạy `scripts\push_secrets.cmd`.

## Ghi chú
- Không có URL thì tính năng tắt; đăng ký vẫn chạy bình thường.
- Google lỗi hoặc chậm cũng không làm hỏng việc đăng ký: API chỉ ghi log `Google Sheet webhook failed`.
- Sửa code script thì phải **Triển khai → Quản lý các bản triển khai → Chỉnh sửa → Phiên bản mới**, URL giữ nguyên.
- Số điện thoại được ghi kèm dấu `'` ở đầu để Sheet không làm mất số 0.
