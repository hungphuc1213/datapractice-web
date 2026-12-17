# LYDATA Studio (Sanity)

Nơi sửa **lý thuyết, quiz, chữ giao diện** của web luyện tập, không cần đụng code. Thiết kế: `architecture.md` §12.

## Chạy trên máy (Windows, cần Node 20+)

```bat
cd apps\studio
npm install
npm run dev
```

Mở http://localhost:3333 , đăng nhập bằng tài khoản Sanity (Liz Learning).

## Đưa Studio lên mạng (miễn phí)

```bat
npm run deploy
```

Studio sẽ ở https://lydata.sanity.studio .

## Quy tắc

- Sửa xong bấm **Publish**. Bản nháp (chưa Publish) không lên web.
- Không tạo/xóa chủ đề, quiz, khóa trong Studio: các document này có ID cố định do script tạo.
- Giữ nguyên biến trong ngoặc nhọn như `{n}`, `{price}`.
- Sửa nhầm: mở document → menu ⋯ → **History** → chọn bản cũ → Restore → Publish.
