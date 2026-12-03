# Đưa web lên mạng: Vercel + backend chạy trên máy này

Mô hình hiện tại (tạm thời, phù hợp để thử nghiệm):

```
Học viên ──https──► https://<project>.vercel.app  (Next.js trên Vercel)
                         │  /api/*  (rewrite trong apps/web/next.config.mjs)
                         ▼
                  https://<random>.trycloudflare.com  (Cloudflare quick tunnel, container "tunnel")
                         ▼
                  API + worker + Postgres + Redis trên máy này (docker compose)
```

- Máy tính phải **bật, mở Docker** thì web mới chấm bài / đăng nhập được.
- Địa chỉ `trycloudflare.com` **đổi mỗi lần container tunnel khởi động lại** → chạy lại `scripts\go_public.cmd` (script tự deploy lại Vercel với địa chỉ mới). Link `vercel.app` của học viên không đổi.
- Muốn ổn định lâu dài: thuê VPS hoặc dùng Cloudflare named tunnel với tên miền riêng.

## 1. Lần đầu

1. Chạy `scripts\update_local.cmd` (api + worker phải đang chạy).
2. Chạy `scripts\go_public.cmd`.
   - Lần đầu sẽ mở trình duyệt để **đăng nhập Vercel** (tạo tài khoản miễn phí nếu chưa có), rồi hỏi tạo project: đặt tên ngắn, ví dụ `lydata` → web ở `https://lydata.vercel.app` (nếu tên đã có người dùng, Vercel thêm hậu tố; xem địa chỉ thật trong Vercel → Project → Domains).
3. Mở file `.env` ở thư mục repo, thêm/sửa:
   ```
   PUBLIC_BASE_URL=https://lydata.vercel.app
   COOKIE_SECURE=true
   ```
   rồi chạy lại `scripts\update_local.cmd`. (`COOKIE_SECURE=true` vẫn dùng được ở `http://localhost` trên Chrome / Edge / Firefox.)
4. Vercel → Project → Settings → Environment Variables (Production): `NEXT_PUBLIC_CONTACT_EMAIL = email liên hệ của trung tâm` (hiện ở trang `/privacy` và `/data-deletion`). Chạy lại `go_public.cmd` để build lại.

## 2. Tạo 2 ứng dụng đăng nhập (Google, GitHub)

Thay `https://lydata.vercel.app` bằng địa chỉ thật của bạn. Callback luôn có dạng
`https://lydata.vercel.app/api/auth/oauth/<google|github>/callback`.

### Google
1. https://console.cloud.google.com → tạo project → **APIs & Services → OAuth consent screen**: User type *External*, điền tên app, email hỗ trợ, link `/privacy`.
2. **Credentials → Create credentials → OAuth client ID** → *Web application*:
   - Authorized JavaScript origins: `https://lydata.vercel.app`
   - Authorized redirect URIs: `https://lydata.vercel.app/api/auth/oauth/google/callback`
3. Consent screen → **Publish app** (nếu để *Testing* thì chỉ tài khoản trong danh sách test user đăng nhập được).
4. Copy Client ID / Client secret vào `.env`: `GOOGLE_CLIENT_ID=`, `GOOGLE_CLIENT_SECRET=`.

### GitHub
1. GitHub → **Settings → Developer settings → OAuth Apps → New OAuth App**:
   - Homepage URL: `https://lydata.vercel.app`
   - Authorization callback URL: `https://lydata.vercel.app/api/auth/oauth/github/callback`
2. Generate client secret → `.env`: `GITHUB_CLIENT_ID=`, `GITHUB_CLIENT_SECRET=`.

Sau khi điền `.env`: chạy `scripts\update_local.cmd`. Nút nào chưa có ID/secret sẽ hiện mờ "Chưa được cấu hình".

## 3. Hằng ngày

- Bật máy → mở Docker → `scripts\go_public.cmd` (nếu tunnel đã khởi động lại).
- Tắt truy cập từ ngoài: `scripts\go_private.cmd`.
- Không đưa file `.env` (chứa secret) lên GitHub / Vercel.

## 4. Lưu ý

- Khi `PUBLIC_BASE_URL` trỏ tới Vercel, bấm Google/GitHub ở `localhost` sẽ quay về bản trên Vercel; đăng nhập bằng email ở localhost vẫn bình thường.
- Quick tunnel của Cloudflare không có cam kết uptime; dùng cho giai đoạn thử nghiệm.
