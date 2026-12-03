# Chạy LYDATA trên Vercel + server Linux

```
Học viên ──► https://community-lydata.vercel.app (Vercel: giao diện Next.js)
                 │  /api/*  (Vercel proxy, cookie vẫn là first-party)
                 ▼
             https://api.<ip-server>.sslip.io (server Linux)
             Caddy (HTTPS) ─► api ─► postgres, redis
                               worker ─► sandbox Docker (chấm bài)
                               backup (pg_dump mỗi đêm 3:00)
```

- **Vercel** chỉ chạy giao diện. API, worker chấm bài (sandbox Docker), PostgreSQL và Redis không chạy được trên Vercel, nên đặt trên server.
- **Chưa cần domain**: `sslip.io` biến IP thành tên miền (`api.203-0-113-10.sslip.io` → `203.0.113.10`), Caddy tự lấy chứng chỉ HTTPS Let's Encrypt. Khi mua domain chỉ cần đổi `API_DOMAIN`.
- **Không còn tunnel**: địa chỉ API cố định, tắt máy cá nhân web vẫn chạy.
- Google/GitHub OAuth **không phải sửa gì**: callback vẫn là `https://community-lydata.vercel.app/api/auth/oauth/...`.

## File liên quan

| File | Chạy ở đâu | Việc |
|---|---|---|
| `docker-compose.prod.yml` | server | postgres, redis, api, worker, caddy, backup (+ tools khi cần) |
| `deploy/Caddyfile` | server | HTTPS cho API |
| `deploy/env.production.example` | server | mẫu `.env.production` |
| `scripts/server/deploy.sh` | server | build sandbox + image, migrate, sync bài, khởi động, kiểm tra HTTPS |
| `scripts/server/restore_db.sh` | server | nạp lại database từ file dump / bản backup |
| `scripts/server/merge_secrets.sh` | server | nhận key OAuth/SMTP/AI từ máy Windows |
| `scripts\server.cmd` | Windows | địa chỉ server (tạo từ `server.cmd.example`, không commit) |
| `scripts\deploy_server.cmd` | Windows | đóng gói code → upload → chạy `deploy.sh` |
| `scripts\push_secrets.cmd` | Windows | chép key Google/GitHub/SMTP/AI từ `.env` lên server |
| `scripts\export_db.cmd` | Windows | chuyển database local (tài khoản, tiến độ) lên server |
| `scripts\deploy_web.cmd` | Windows | deploy giao diện lên Vercel, trỏ `/api` về server |

## Lần đầu (khoảng 30-45 phút)

### Bước 0. Chuẩn bị server
Làm theo `docs/server-setup.md` **mục 0-7** (bỏ qua mục 8 tên miền). Bắt buộc có:
- Đăng nhập `ssh deploy@IP_SERVER` bằng key, **không hỏi mật khẩu** (các script chạy ssh/scp tự động).
- Cổng **80 và 443** mở ở cả `ufw` và firewall của nhà cung cấp (Caddy cần cổng 80 để xin chứng chỉ).
- `docker run --rm hello-world` chạy được bằng user `deploy`.
- Thư mục `/opt/lydata` thuộc user `deploy`.

### Bước 1. Khai báo server trên máy Windows
Chép `scripts\server.cmd.example` thành `scripts\server.cmd`, sửa dòng `SERVER`:
```bat
set "SERVER=deploy@<IP_SERVER>"
```
Dòng `API_URL` để nguyên, sửa ở bước 3.

### Bước 2. Deploy backend
```bat
scripts\deploy_server.cmd
```
Lần đầu mất 10-20 phút (build 3 sandbox + image, sync toàn bộ bài). Script tự tạo `/opt/lydata/.env.production` với mật khẩu database và `JWT_SECRET` ngẫu nhiên. Cuối cùng in ra:
```
DEPLOY OK. API_URL for scripts\server.cmd on Windows: https://api.<ip>.sslip.io
```

### Bước 3. Điền API_URL
Sửa `scripts\server.cmd`, dòng `API_URL` = địa chỉ vừa in.

### Bước 4. Chép key đăng nhập Google/GitHub, SMTP, AI lên server
```bat
scripts\push_secrets.cmd
```
Script chỉ chép các dòng `GOOGLE_CLIENT_*`, `GITHUB_CLIENT_*`, `SMTP_*`, `ANTHROPIC_API_KEY`, `INSIGHT_MODEL` từ `.env` local, xóa file tạm ở cả hai đầu và khởi động lại API.

### Bước 5. Chuyển dữ liệu học viên (nếu muốn giữ tài khoản, tiến độ, bài nộp, thảo luận)
Bật Docker local (`scripts\update_local.cmd`), rồi:
```bat
scripts\export_db.cmd
```
Gõ `YES` để xác nhận. Database trên server bị **thay hoàn toàn** bằng bản local. Không chạy bước này thì server bắt đầu với database trống; tạo tài khoản admin trên server (lệnh hỏi mật khẩu):
```bash
cd /opt/lydata && docker compose -f docker-compose.prod.yml --env-file .env.production exec api python -m app.cli create-user --email <email> --name "Admin" --role admin
```

### Bước 6. Trỏ Vercel về server
```bat
scripts\deploy_web.cmd
```

### Bước 7. Kiểm tra
1. Mở https://community-lydata.vercel.app, đăng nhập Google và GitHub.
2. Mở một bài SQL, bấm Run rồi Submit, ra kết quả chấm.
3. Tắt tunnel local: `scripts\go_private.cmd`. Từ giờ có thể tắt Docker trên máy cá nhân.

> Đổi `JWT_SECRET` (server mới tự sinh) nên mọi người phải đăng nhập lại một lần. Bình thường.

## Cập nhật hằng ngày

| Bạn vừa sửa | Chạy |
|---|---|
| API, worker, grader, sandbox, bài tập, bài học, quiz | `scripts\deploy_server.cmd` |
| Sửa grader và muốn chấm lại mọi lời giải mẫu | `scripts\deploy_server.cmd full` |
| Giao diện (`apps/web`) | `scripts\deploy_web.cmd` |
| Cả hai | `deploy_server.cmd` trước, `deploy_web.cmd` sau |

Vẫn nên chạy `scripts\update_local.cmd` và test ở local trước khi đẩy lên server. `update_local` còn kiểm tra đáp án Excel, bước này `deploy.sh` không làm.

## Vận hành trên server

SSH vào server, rồi đặt alias cho gọn:
```bash
cd /opt/lydata
alias dc='docker compose -f docker-compose.prod.yml --env-file .env.production'
dc ps                      # trạng thái các container
dc logs -f --tail 100 api  # log API (thay api bằng worker, caddy, backup)
dc restart api worker
```

### Sao lưu database
- Container `backup` chạy `pg_dump` lúc 3:00 mỗi đêm vào volume `lydata-backups`: giữ 7 bản ngày, 4 bản tuần, 6 bản tháng.
- Xem danh sách: `docker run --rm -v lydata-backups:/b alpine ls -lR /b`
- Sao lưu ngay: `dc exec backup /backup.sh`
- Khôi phục bản mới nhất: `bash scripts/server/restore_db.sh backup:last/practice-latest.dump`
- Tải bản sao về máy Windows (nên làm hằng tuần, phòng hỏng server):
  ```bat
  ssh deploy@IP_SERVER "docker run --rm -v lydata-backups:/b alpine cat /b/last/practice-latest.dump" > lydata-backup.dump
  ```

### Khi mua domain
1. DNS: bản ghi `A` cho `api.tenmien.com` → IP server.
2. Trên server sửa `API_DOMAIN=api.tenmien.com` trong `.env.production`, chạy `dc up -d caddy`.
3. Sửa `API_URL` trong `scripts\server.cmd`, chạy `scripts\deploy_web.cmd`.

## Sự cố thường gặp

| Hiện tượng | Nguyên nhân / cách xử lý |
|---|---|
| `DEPLOY OK` không hiện, `API not reachable over HTTPS` | Cổng 80/443 chưa mở ở firewall nhà cung cấp. Xem `dc logs caddy`. Nếu log báo `rateLimited` (sslip.io dùng chung giới hạn Let's Encrypt), đổi `API_DOMAIN` sang `api.<ip-dashes>.nip.io` rồi `dc up -d caddy`, hoặc dùng domain riêng. |
| `ssh` hỏi mật khẩu, script treo | Chưa cài SSH key (server-setup.md mục 2). |
| Run/Submit báo `System error` | Sandbox chưa build hoặc lỗi: `dc logs worker`. Chạy lại `deploy_server.cmd`. |
| Vercel báo lỗi `/api` 502/504 | API đang khởi động lại hoặc server tắt: `dc ps`. |
| Đăng nhập xong vẫn bị đá ra | `PUBLIC_BASE_URL` trong `.env.production` phải đúng địa chỉ Vercel (`https://community-lydata.vercel.app`). |

## Tăng cường bảo mật sandbox (nên làm sau khi chạy ổn)

Code học viên đang chạy trong container `runc`: không có mạng, giới hạn RAM/CPU/process, user không phải root. Lớp cách ly mạnh hơn là **gVisor**:
```bash
sudo apt install -y apt-transport-https
curl -fsSL https://gvisor.dev/archive.key | sudo gpg --dearmor -o /usr/share/keyrings/gvisor-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/gvisor-archive-keyring.gpg] https://storage.googleapis.com/gvisor/releases release main" | sudo tee /etc/apt/sources.list.d/gvisor.list
sudo apt update && sudo apt install -y runsc
sudo runsc install && sudo systemctl restart docker
```
Sau đó trong `.env.production` đổi `SANDBOX_RUNTIME=runsc`, chạy `dc up -d worker`, rồi Submit thử một bài mỗi loại (SQL, Python, Excel).
