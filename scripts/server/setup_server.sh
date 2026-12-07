#!/usr/bin/env bash
# scripts/server/setup_server.sh — prepare a FRESH Ubuntu 24.04 machine to run LYDATA (docs/server-recovery.md).
# Run once on the server as the admin user (it uses sudo):
#   curl / scp this file to the server, then:  bash setup_server.sh
# Installs: OpenSSH, Docker Engine + Compose, Git, cloudflared, fail2ban, unattended security updates.
# Sets: timezone Asia/Ho_Chi_Minh, firewall (SSH only: the Cloudflare tunnel needs no open port), no sleep /
# suspend, laptop lid ignored, Docker log size limits, /opt/lydata owned by this user. Safe to run again.
set -euo pipefail
ME="$(id -un)"
say() { printf '\n=== %s ===\n' "$*"; }

say "1/7 System update + base tools"
sudo apt-get update
sudo DEBIAN_FRONTEND=noninteractive apt-get upgrade -y
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y openssh-server git curl ca-certificates nano htop fail2ban unattended-upgrades
sudo timedatectl set-timezone Asia/Ho_Chi_Minh
sudo systemctl enable --now ssh fail2ban

say "2/7 Docker Engine + Compose"
if ! command -v docker >/dev/null 2>&1; then
  sudo install -m 0755 -d /etc/apt/keyrings
  sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
  sudo chmod a+r /etc/apt/keyrings/docker.asc
  echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$VERSION_CODENAME") stable" \
    | sudo tee /etc/apt/sources.list.d/docker.list >/dev/null
  sudo apt-get update
  sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
fi
echo '{ "log-driver": "json-file", "log-opts": { "max-size": "20m", "max-file": "3" } }' | sudo tee /etc/docker/daemon.json >/dev/null
sudo systemctl restart docker
sudo systemctl enable docker containerd
sudo usermod -aG docker "$ME"

say "3/7 cloudflared"
if ! command -v cloudflared >/dev/null 2>&1; then
  sudo mkdir -p --mode=0755 /usr/share/keyrings
  curl -fsSL https://pkg.cloudflare.com/cloudflare-main.gpg | sudo tee /usr/share/keyrings/cloudflare-main.gpg >/dev/null
  echo "deb [signed-by=/usr/share/keyrings/cloudflare-main.gpg] https://pkg.cloudflare.com/cloudflared any main" \
    | sudo tee /etc/apt/sources.list.d/cloudflared.list >/dev/null
  sudo apt-get update && sudo apt-get install -y cloudflared
fi

say "4/7 Firewall: SSH only"
sudo ufw allow OpenSSH
sudo ufw --force enable

say "5/7 Never sleep (server), keep running with the lid closed"
sudo systemctl mask sleep.target suspend.target hibernate.target hybrid-sleep.target
sudo sed -i 's/^#\?HandleLidSwitch=.*/HandleLidSwitch=ignore/; s/^#\?HandleLidSwitchExternalPower=.*/HandleLidSwitchExternalPower=ignore/' /etc/systemd/logind.conf
sudo systemctl restart systemd-logind || true

say "6/7 Swap (only when there is none)"
if ! swapon --show | grep -q .; then
  sudo fallocate -l 4G /swapfile && sudo chmod 600 /swapfile && sudo mkswap /swapfile && sudo swapon /swapfile
  echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab >/dev/null
fi

say "7/7 Code folder"
sudo mkdir -p /opt/lydata
sudo chown "$ME:$ME" /opt/lydata

echo
echo "SETUP DONE. Log out and back in (Docker group), then from Windows follow docs/server-recovery.md step 3."
sg docker -c "docker run --rm hello-world" >/dev/null && echo "Docker works." || echo "Docker check: log out/in, then run: docker run --rm hello-world"
