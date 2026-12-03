# Cài đặt server Linux để chạy LYDATA (web + chấm bài)

Hướng dẫn cho **Ubuntu 22.04 / 24.04 LTS 64-bit** (bản Linux dễ cài nhất). Nếu server là Debian 12 thì các lệnh gần như y hệt, chỉ khác ở bước 6 (đổi `ubuntu` thành `debian`). CentOS / Rocky / AlmaLinux: báo lại để có lệnh riêng.

Toàn bộ hệ thống chạy bằng Docker, nên trên server **chỉ cần**: Docker Engine + Docker Compose, git, tường lửa và vài công cụ bảo mật. **Không cài** PostgreSQL, Redis, Python, Node.js hay nginx trực tiếp lên server: chúng đều nằm trong container.

---

## 0. Chuẩn bị trước

- **Cấu hình tối thiểu**: 2 vCPU, 4 GB RAM, 40 GB SSD. Nhiều học viên nộp bài cùng lúc: 4 vCPU / 8 GB.
- **Có quyền root** (hoặc user có `sudo`) và **IP public** của server.
- Ở trang quản lý của nhà cung cấp server (firewall / security group), **mở cổng 22, 80, 443**.
- Kiểm tra hệ điều hành sau khi đăng nhập:
  ```bash
  cat /etc/os-release; uname -m; nproc; free -h; df -h /
  ```
  `uname -m` phải ra `x86_64` hoặc `aarch64`.

## 1. Đăng nhập và cập nhật hệ thống

Từ máy Windows mở **PowerShell**:
```powershell
ssh root@IP_SERVER
```
Trên server:
```bash
apt update && apt upgrade -y
apt install -y ca-certificates curl git htop unzip nano
timedatectl set-timezone Asia/Ho_Chi_Minh
reboot   # nếu bản cập nhật yêu cầu khởi động lại
```

## 2. Tạo user riêng (không chạy mọi thứ bằng root)

```bash
adduser deploy                 # đặt mật khẩu cho user deploy
usermod -aG sudo deploy
```

### Đăng nhập bằng SSH key (an toàn hơn mật khẩu)
Trên **máy Windows** (PowerShell), nếu chưa có key:
```powershell
ssh-keygen -t ed25519          # Enter 3 lần là được
type $env:USERPROFILE\.ssh\id_ed25519.pub | ssh deploy@IP_SERVER "mkdir -p ~/.ssh && chmod 700 ~/.ssh && cat >> ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys"
```
Thử đăng nhập lại: `ssh deploy@IP_SERVER` → vào được mà **không hỏi mật khẩu** là xong.

### Tắt đăng nhập bằng mật khẩu và đăng nhập root (chỉ làm SAU khi key đã chạy)
```bash
sudo nano /etc/ssh/sshd_config.d/99-hardening.conf
```
Dán vào:
```
PermitRootLogin no
PasswordAuthentication no
```
Lưu (Ctrl+O, Enter, Ctrl+X) rồi:
```bash
sudo systemctl restart ssh
```
Mở **một cửa sổ PowerShell khác** thử `ssh deploy@IP_SERVER` vẫn vào được rồi mới đóng phiên cũ.

## 3. Tường lửa (ufw)

```bash
sudo ufw allow OpenSSH
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
sudo ufw status
```

## 4. Bảo mật tự động

```bash
sudo apt install -y fail2ban unattended-upgrades
sudo systemctl enable --now fail2ban
sudo dpkg-reconfigure -plow unattended-upgrades   # chọn Yes
```
- `fail2ban`: chặn IP dò mật khẩu SSH.
- `unattended-upgrades`: tự cài bản vá bảo mật.

## 5. Bộ nhớ swap (nếu RAM ≤ 4 GB)

Tránh server bị treo khi build Docker hoặc nhiều bài chấm cùng lúc:
```bash
sudo fallocate -l 4G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
free -h      # dòng Swap phải hiện 4.0Gi
```

## 6. Docker Engine + Docker Compose (bản chính thức của Docker)

Không dùng gói `docker.io` cũ của Ubuntu, không cài Docker Desktop.
```bash
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}") stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```
Cho user `deploy` dùng Docker không cần `sudo`:
```bash
sudo usermod -aG docker deploy
exit        # thoát rồi ssh vào lại để quyền có hiệu lực
```
Giới hạn dung lượng log của container (tránh đầy ổ):
```bash
sudo nano /etc/docker/daemon.json
```
```json
{ "log-driver": "json-file", "log-opts": { "max-size": "20m", "max-file": "3" } }
```
```bash
sudo systemctl restart docker
sudo systemctl enable docker containerd
```
Kiểm tra:
```bash
docker run --rm hello-world
docker compose version
```

## 7. Thư mục chứa code

```bash
sudo mkdir -p /opt/lydata
sudo chown deploy:deploy /opt/lydata
```
Đưa code lên server, chọn **một** trong hai cách:

- **Qua GitHub (khuyên dùng, cập nhật bằng 1 lệnh)**: đẩy repo lên một repo **private** trên GitHub, rồi trên server tạo deploy key:
  ```bash
  ssh-keygen -t ed25519 -f ~/.ssh/github_lydata -N ""
  cat ~/.ssh/github_lydata.pub    # dán vào GitHub → repo → Settings → Deploy keys → Add (Read-only)
  printf 'Host github.com\n  IdentityFile ~/.ssh/github_lydata\n' >> ~/.ssh/config
  git clone git@github.com:<tai-khoan>/<repo>.git /opt/lydata
  ```
- **Chép thẳng từ máy Windows**: dùng WinSCP (giao diện kéo thả) chép thư mục repo vào `/opt/lydata`, **bỏ qua** `node_modules`, `.next`, `.venv`, `build`, file `.env`.

> File `.env` (chứa mật khẩu, secret) **không** đưa lên GitHub. Trên server sẽ tạo file `.env` riêng với mật khẩu mới.

## 8. Tên miền

Ở trang quản lý DNS của tên miền: thêm bản ghi `A`, Name `@` → IP server (nếu dùng Cloudflare: Proxy status **DNS only**). Thêm `www` nếu cần. Kiểm tra trên server:
```bash
getent hosts tenmien.com     # phải ra đúng IP server
```

## 9. Những thứ KHÔNG cần cài

| Không cài | Vì sao |
|---|---|
| PostgreSQL, Redis | Chạy trong container (docker compose) |
| Python, Node.js | Build trong Docker image |
| nginx / Apache / certbot | Caddy trong docker compose tự lo HTTPS |
| Docker Desktop | Chỉ dành cho máy cá nhân |
| Cloudflare Tunnel | Server có IP public, Caddy lo HTTPS (giao diện vẫn chạy trên Vercel: xem `docs/deploy-server.md`) |

## 10. Kiểm tra lần cuối trước khi deploy

```bash
docker run --rm hello-world && docker compose version && git --version && sudo ufw status && free -h && df -h /
```
Gửi kết quả lệnh này + kết quả `cat /etc/os-release` + tên miền để chuẩn bị bước deploy: `docker-compose.prod.yml`, `Caddyfile`, file `.env` mẫu cho server, script `deploy.sh` và lịch sao lưu database hằng đêm.
