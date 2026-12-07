# Sao lưu và dựng lại server LYDATA

Server ở nhà (Ubuntu 24.04, user `lydata`, IP LAN `192.168.1.30`) chạy API, worker chấm bài, PostgreSQL, Redis và Cloudflare Tunnel. Giao diện ở Vercel. File này dùng khi: cài sao lưu lần đầu, hoặc **server hỏng / thay máy** và cần dựng lại.

## Những gì cần giữ để dựng lại được

| Thứ | Nằm ở đâu | Cách giữ |
| --- | --- | --- |
| Code, đề bài, bài học, script | GitHub (repo private `datapractice-web`) + máy Windows | `git push` sau mỗi lần sửa |
| Database (tài khoản, tiến độ, bài nộp, đơn Premium, ảnh) | Server, volume Docker `pgdata`; bản sao đêm trong volume `lydata-backups` (cùng ổ) | `scripts\pull_backup.cmd` chép một bản mới mỗi đêm vào `Google Drive\LYDATA-backups` (giữ 30 bản) |
| Cấu hình server `.env.production` (mật khẩu DB, JWT_SECRET, khoá OAuth/SMTP/AI, chế độ tunnel) | `/opt/lydata/.env.production` trên server | `scripts\save_server_config.cmd` chép vào `Google Drive\LYDATA-config` (chạy lại mỗi khi đổi khoá) |
| Khoá trong `.env` local (OAuth, SMTP, Gemini, PAYMENT_BANKS, ADMIN_NOTIFY_EMAILS) | Máy Windows | Đã có; `scripts\push_secrets.cmd` đẩy lên server |
| Địa chỉ server cho script Windows | `scripts\server.cmd` (không vào Git) | `save_server_config.cmd` chép kèm một bản vào Drive |

File dump và `.env.production` chứa **dữ liệu cá nhân và mật khẩu**: chỉ để trong Google Drive của bạn (bật xác minh 2 bước), không đưa vào Git, không chia sẻ thư mục.

## Cài sao lưu tự động (làm một lần)

1. Google Drive for desktop đã cài (ổ `G:`). Script tự tìm thư mục `G:\My Drive`; nếu tên khác, thêm vào `scripts\server.cmd`: `set "BACKUP_ROOT=G:\<tên thư mục>"`.
2. Thử tay một lần (cmd hoặc PowerShell, trong `D:\Web - Practice SQL`):
   ```bat
   scripts\pull_backup.cmd
   scripts\save_server_config.cmd
   ```
   Phải thấy `OK: <số> bytes` và `Saved: ...`. Mở `G:\My Drive\LYDATA-backups` kiểm tra có file `lydata-YYYYMMDD-HHMM.dump`.
3. Đặt lịch chạy 4:00 sáng mỗi ngày (PowerShell, chạy một lần). Máy Windows tắt lúc 4:00 thì lần bật sau tự chạy bù:
   ```powershell
   $a = New-ScheduledTaskAction -Execute "cmd.exe" -Argument '/c set NOPAUSE=1&& "D:\Web - Practice SQL\scripts\pull_backup.cmd"'
   $t = New-ScheduledTaskTrigger -Daily -At 4am
   $s = New-ScheduledTaskSettingsSet -StartWhenAvailable
   Register-ScheduledTask -TaskName "LYDATA backup" -Action $a -Trigger $t -Settings $s -Description "Nightly LYDATA database backup to Google Drive"
   ```
   Kiểm tra: `Start-ScheduledTask -TaskName "LYDATA backup"`, chờ 1 phút, xem file mới trong Drive và dòng mới trong `LYDATA-backups\backup-log.txt`.
4. Mỗi tuần nhìn `backup-log.txt` một lần: dòng cuối phải là `OK` của ngày gần nhất.

## Dựng lại server khi hỏng (khoảng 1 giờ)

**Bước 1. Cài Ubuntu Server 24.04** trên máy (mới hoặc cũ), tạo user `lydata`, nối mạng. Nên đặt lại IP `192.168.1.30` (DHCP reservation trên router); IP khác thì sửa `SERVER` trong `scripts\server.cmd`.

**Bước 2. Cài phần mềm bằng một script** (từ Windows, PowerShell):
```powershell
cd "D:\Web - Practice SQL"
scp scripts\server\setup_server.sh lydata@192.168.1.30:~/
ssh lydata@192.168.1.30 "bash ~/setup_server.sh"
```
(Hỏi mật khẩu `lydata` vài lần: bình thường.) Sau đó cài lại SSH key cho Windows:
```powershell
ssh-keygen -R 192.168.1.30
type $env:USERPROFILE\.ssh\id_ed25519.pub | ssh lydata@192.168.1.30 "mkdir -p ~/.ssh && chmod 700 ~/.ssh && cat >> ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys"
ssh lydata@192.168.1.30 "echo ok"
```
Phải in `ok` mà không hỏi mật khẩu.

**Bước 3. Đặt lại cấu hình cũ** (để giữ nguyên JWT_SECRET và mật khẩu DB, học viên không phải đăng nhập lại):
```powershell
ssh lydata@192.168.1.30 "mkdir -p /opt/lydata"
scp "G:\My Drive\LYDATA-config\env.production-YYYYMMDD" lydata@192.168.1.30:/opt/lydata/.env.production
ssh lydata@192.168.1.30 "chmod 600 /opt/lydata/.env.production"
```
Chọn file `env.production-...` mới nhất. Không có file này thì bỏ qua bước 3: lần deploy đầu tự tạo cấu hình mới, rồi chạy `scripts\push_secrets.cmd` sau bước 4.

**Bước 4. Deploy code**
```bat
scripts\deploy_server.cmd
```
Cuối cùng phải thấy `DEPLOY OK`.

**Bước 5. Nạp lại database từ Google Drive** (bản mới nhất trong `LYDATA-backups`):
```bat
scripts\restore_backup.cmd "G:\My Drive\LYDATA-backups\lydata-YYYYMMDD-HHMM.dump"
```
Gõ `YES`. Cuối cùng in `RESTORE DONE. Users: <số tài khoản>`.

**Bước 6. Trỏ web về server mới**
```bat
scripts\deploy_web.cmd
```
Kiểm tra: đăng nhập, Run/Submit một bài, trang hồ sơ có số bài đã giải như cũ. Mất tối đa dữ liệu của một ngày (từ bản backup 4:00 gần nhất).

## Vận hành thường ngày

| Việc | Lệnh |
| --- | --- |
| Server vừa khởi động lại (mất điện, reboot) | `scripts\deploy_web.cmd` (địa chỉ tunnel đổi) |
| Sửa API, worker, bài tập, bài học | `scripts\deploy_server.cmd` |
| Sửa giao diện | `scripts\deploy_web.cmd` |
| Đổi khoá trong `.env` | `scripts\push_secrets.cmd` rồi `scripts\save_server_config.cmd` |
| Sao lưu ngay (trước khi làm việc lớn) | `scripts\pull_backup.cmd` |
| Lỡ xoá / làm hỏng dữ liệu | `scripts\restore_backup.cmd "<file .dump trong Drive>"` |

Không chạy `do-release-upgrade` (giữ Ubuntu 24.04), không chạy `docker volume rm` hay `docker system prune --volumes` trên server.
