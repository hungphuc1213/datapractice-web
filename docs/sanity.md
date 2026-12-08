# Sanity: sửa lý thuyết, quiz, chữ giao diện không cần code

Thiết kế: `architecture.md` §12. Studio: https://lydata.sanity.studio (sau khi `npm run deploy`).

## 1. Đưa lên chính thức (làm một lần)

### 1.1. Tạo token đọc (Viewer)
sanity.io/manage → project **ED_Web_Community** → **API → Tokens → Add API token**: tên `lydata-api-read`, quyền **Viewer**. Chép token (chỉ hiện một lần).

### 1.2. Tạo mã bí mật cho webhook
PowerShell: `[guid]::NewGuid().ToString("N") + [guid]::NewGuid().ToString("N")` → một chuỗi 64 ký tự.
sanity.io/manage → **API → Webhooks** → mở lần lượt 2 webhook `LYDATA API ...` và `LYDATA Web ...` → **Edit webhook** → dán chuỗi đó vào ô **Secret** → **Save**.

### 1.3. Server (API)
Thêm vào file `.env` ở gốc repo (máy Windows):
```
CONTENT_SOURCE=sanity
SANITY_READ_TOKEN=<token ở 1.1>
SANITY_WEBHOOK_SECRET=<chuỗi ở 1.2>
```
Rồi:
```bat
scripts\push_secrets.cmd
scripts\deploy_server.cmd
```
Cuối log deploy có một khối JSON `"topics_seen": 92, "quizzes_seen": 176, "skipped": []` (lần đầu `topics_updated` = 0 vì nội dung trùng Git).

### 1.4. Web (Vercel)
vercel.com → project của web → **Settings → Environment Variables** → thêm cho **Production**:
`SANITY_WEBHOOK_SECRET` = chuỗi ở 1.2. Rồi `scripts\deploy_web.cmd`.

### 1.5. Studio
```bat
cd apps\studio
npm install
npm run deploy
```

## 2. Kiểm tra
1. Studio → Chữ giao diện → Xếp hạng → "Đầu trang & các tab" → sửa "Bảng xếp hạng" thành "Bảng xếp hạng tuần" → **Publish**. Sau ~5 giây tải lại https://community-lydata.vercel.app/rankings (Ctrl+F5) thấy chữ mới. Sửa lại như cũ, Publish.
2. Studio → Lý thuyết & Quiz → một chủ đề → một quiz → sửa phần giải thích một câu → Publish → làm quiz trên web, xem giải thích mới.
3. Không thấy thay đổi: sanity.io/manage → API → Webhooks → mở webhook → **Attempts**: mã 200 là đúng; 401 = secret ở Sanity khác server/Vercel; 404 = server chưa đặt `CONTENT_SOURCE=sanity`.

## 3. Hằng ngày
- Sửa → **Publish**. Bản nháp không lên web.
- Giữ nguyên biến trong ngoặc nhọn `{n}`; Studio báo lỗi nếu thiếu.
- Tìm nhanh: Ctrl+K, gõ vài chữ đang thấy trên web.
- Chủ đề / quiz mới, đề bài, dataset, giá tiền: vẫn sửa trong code (Git).

## 4. Khi có sự cố
| Sự cố | Cách xử lý |
|---|---|
| Sửa nhầm | Mở document → ⋯ → History → chọn bản cũ → Restore → Publish |
| Web chưa cập nhật lý thuyết/quiz | Trên server: `docker compose -f docker-compose.prod.yml exec api python -m app.cli sync-sanity` |
| Muốn quay về nội dung trong Git | `.env`: `CONTENT_SOURCE=git` → `push_secrets.cmd` → `deploy_server.cmd` |
| Chữ giao diện lỗi | Vercel: thêm `UI_TEXT_SOURCE=off` → redeploy (web dùng chữ trong code) |
